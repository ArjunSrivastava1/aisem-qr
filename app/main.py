# app/main.py

from fastapi import FastAPI, HTTPException, Form
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import List, Optional
import pandas as pd
from io import BytesIO
import tempfile
import zipfile
import os
from datetime import datetime #batch processing was improved for this
import json
from app.url_validator import URLValidator


# Import modules
from .mock_llm import generate_metadata #switched stand to relative ports
from .qr_gen import generate_qr_code

app = FastAPI(title="QR AI Enricher API", description="API for generating organized QR codes with AI-generated metadata.")

# Pydantic model for a single item
class QRRequest(BaseModel):
    url: str
    product_name: Optional[str] = None

# Pydantic model for a batch request (list of items)
class BatchQRRequest(BaseModel):
    items: List[QRRequest]

@app.get("/")
def read_root():
    return {"message": "QR AI Enricher API is running!"}

@app.post("/generate-single/")
async def generate_single_qr(request: QRRequest):
    """Endpoint to generate a single QR code and its metadata."""
    try:
        # 1. Generate metadata using our mock AI
        metadata = generate_metadata(request.url, request.product_name)
        
        # 2. Generate QR Code image from the ORIGINAL URL
        img_buffer = generate_qr_code(request.url)
        
        # 3. Return the image with the AI-generated filename
        return StreamingResponse(
            content=img_buffer,
            media_type="image/png",
            headers={"Content-Disposition": f"attachment; filename={metadata['ai_generated_filename']}"}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating QR code: {str(e)}")


@app.post("/generate-batch/")
async def generate_batch_qr(request: BatchQRRequest):
    """Endpoint to process a batch of URLs and return a ZIP file."""
    try:
        qr_files = []
        metadata_list = []
        
        # Extract URLs for validation
        urls = [item.url for item in request.items]
        
        # Validate URLs first
        async with URLValidator() as validator:
            validation_results = await validator.validate_batch(urls)
        
        # Filter out invalid URLs
        valid_urls = {result['url']: result for result in validation_results if result['valid']}
        
        with tempfile.TemporaryDirectory() as temp_dir:
            processed_count = 0
            skipped_count = 0
            
            for item in request.items:
                # Skip invalid URLs
                if item.url not in valid_urls:
                    skipped_count += 1
                    continue
                
                # Generate metadata and QR code for valid URLs
                metadata = generate_metadata(item.url, item.product_name)
                img_buffer = generate_qr_code(item.url)

                # Save the image
                file_path = os.path.join(temp_dir, metadata['ai_generated_filename'])
                with open(file_path, "wb") as f:
                    f.write(img_buffer.getbuffer())

                qr_files.append(file_path)
                
                # Add validation info to metadata
                validation_info = valid_urls[item.url]
                metadata_list.append({
                    "original_url": item.url,
                    "original_product_name": item.product_name or "",
                    "extracted_category": metadata.get("extracted_category", ""),
                    "extracted_brand": metadata.get("extracted_brand", ""),
                    "extracted_price_range": metadata.get("extracted_price_range", ""),
                    "ai_generated_filename": metadata["ai_generated_filename"],
                    "ai_generated_summary": metadata["ai_generated_summary"],
                    "ai_generated_tags": metadata["ai_generated_tags"],
                    "validation_status": "valid",
                    "http_status": validation_info.get('status_code'),
                    "response_time": validation_info.get('response_time'),
                    "final_url": validation_info.get('final_url', item.url)
                })
                processed_count += 1

            # Add validation summary to stats
            if metadata_list:
                df = pd.DataFrame(metadata_list)
                
                # Create output files
                csv_path = os.path.join(temp_dir, "metadata.csv")
                df.to_csv(csv_path, index=False)
                qr_files.append(csv_path)
                
                # JSON files
                json_path = os.path.join(temp_dir, "metadata.json")
                with open(json_path, 'w', encoding='utf-8') as f:
                    json.dump(metadata_list, f, indent=2, ensure_ascii=False)
                qr_files.append(json_path)
                
                # Enhanced stats with validation info
                stats = {
                    "processing_summary": {
                        "total_urls_received": len(request.items),
                        "valid_urls_processed": processed_count,
                        "invalid_urls_skipped": skipped_count,
                        "success_rate": f"{(processed_count/len(request.items))*100:.1f}%",
                        "categories_distribution": df['extracted_category'].value_counts().to_dict(),
                        "brands_distribution": df['extracted_brand'].value_counts().to_dict(),
                        "processing_timestamp": datetime.now().isoformat(),
                        "validation_stats": {
                            "avg_response_time": df['response_time'].mean(),
                            "status_codes_distribution": df['http_status'].value_counts().to_dict()
                        }
                    }
                }
                
                stats_path = os.path.join(temp_dir, "processing_stats.json")
                with open(stats_path, 'w', encoding='utf-8') as f:
                    json.dump(stats, f, indent=2, ensure_ascii=False)
                qr_files.append(stats_path)
            else:
                raise HTTPException(status_code=400, detail="No valid URLs to process")

            # Create ZIP file
            zip_buffer = BytesIO()
            with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zipf:
                for file in qr_files:
                    zipf.write(file, os.path.basename(file))
            zip_buffer.seek(0)

        return StreamingResponse(
            content=zip_buffer,
            media_type="application/zip",
            headers={"Content-Disposition": "attachment; filename=qrcodes_bundle.zip"}
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing batch: {str(e)}")

# For testing without a frontend - simple form endpoint
@app.post("/test-form/")
async def handle_form(url: str = Form(...), product_name: str = Form(None)):
    """A simple endpoint to test with a form."""
    return await generate_single_qr(QRRequest(url=url, product_name=product_name))

# Health check endpoint
@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "QR AI Enricher API"}