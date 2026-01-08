import streamlit as st
import pandas as pd
import requests
import io
from typing import List, Dict
import asyncio
import aiohttp
from app.url_validator import URLValidator

# Configure the page with Catppuccin theme
st.set_page_config(
    page_title="AISEM-QR", 
    page_icon="🔗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Catppuccin Mocha Theme CSS
st.markdown("""
<style>
    /* Catppuccin Mocha Color Palette */
    :root {
        --rosewater: #f5e0dc;
        --flamingo: #f2cdcd;
        --pink: #f5c2e7;
        --mauve: #cba6f7;
        --red: #f38ba8;
        --maroon: #eba0ac;
        --peach: #fab387;
        --yellow: #f9e2af;
        --green: #a6e3a1;
        --teal: #94e2d5;
        --sky: #89dceb;
        --sapphire: #74c7ec;
        --blue: #89b4fa;
        --lavender: #b4befe;
        --text: #cdd6f4;
        --subtext1: #bac2de;
        --subtext0: #a6adc8;
        --overlay2: #9399b2;
        --overlay1: #7f849c;
        --overlay0: #6c7086;
        --surface2: #585b70;
        --surface1: #45475a;
        --surface0: #313244;
        --base: #1e1e2e;
        --mantle: #181825;
        --crust: #11111b;
    }

    .main-header {
        font-size: 3rem;
        background: linear-gradient(135deg, var(--mauve) 0%, var(--blue) 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 1rem;
        font-weight: 800;
    }

    .sub-header {
        font-size: 1.2rem;
        color: var(--subtext1);
        text-align: center;
        margin-bottom: 2rem;
    }

    /* Main container styling */
    .main {
        background-color: var(--base);
        color: var(--text);
    }

    .stApp {
        background-color: var(--base);
    }

    /* Sidebar styling */
    .css-1d391kg, .css-1lcbmhc {
        background-color: var(--mantle) !important;
    }

    /* Card-like containers */
    .card {
        background-color: var(--surface0);
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 4px solid var(--mauve);
        margin-bottom: 1rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }

    .success-card {
        background-color: var(--surface0);
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 4px solid var(--green);
        margin-bottom: 1rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }

    .warning-card {
        background-color: var(--surface0);
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 4px solid var(--peach);
        margin-bottom: 1rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }

    .error-card {
        background-color: var(--surface0);
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 4px solid var(--red);
        margin-bottom: 1rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }

    /* Button styling */
    .stButton button {
        background: linear-gradient(135deg, var(--mauve) 0%, var(--blue) 100%);
        color: var(--base);
        border: none;
        padding: 0.75rem 1.5rem;
        border-radius: 8px;
        font-weight: 600;
        transition: all 0.3s ease;
    }

    .stButton button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(203, 166, 247, 0.3);
    }

    /* Metric cards */
    .metric-card {
        background-color: var(--surface1);
        padding: 1rem;
        border-radius: 8px;
        text-align: center;
        border: 1px solid var(--surface2);
    }

    /* File uploader styling */
    .stFileUploader {
        background-color: var(--surface0);
        border: 2px dashed var(--surface2);
        border-radius: 12px;
        padding: 2rem;
    }

    /* Progress and spinner */
    .stSpinner > div {
        border-color: var(--mauve) transparent transparent transparent;
    }

    /* Expander styling */
    .streamlit-expanderHeader {
        background-color: var(--surface1) !important;
        color: var(--text) !important;
        border-radius: 8px !important;
    }

    /* Dataframe styling */
    .dataframe {
        background-color: var(--surface0) !important;
        color: var(--text) !important;
    }

    /* Download button specific */
    .download-btn {
        background: linear-gradient(135deg, var(--green) 0%, var(--teal) 100%) !important;
    }
</style>
""", unsafe_allow_html=True)

async def validate_urls_with_feedback(urls):
    """Validate URLs with real-time progress"""
    async with URLValidator(timeout=8, max_concurrent=5) as validator:
        return await validator.validate_batch(urls)

# Sidebar content
def render_sidebar():
    with st.sidebar:
        st.markdown("""
        <div style='text-align: center; margin-bottom: 2rem;'>
            <h2 style='color: var(--mauve); margin-bottom: 0;'>🔗 AISEM-QR</h2>
            <p style='color: var(--subtext1); font-size: 0.9rem;'>AI-Powered QR Generation</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### 🎯 How It Works")
        st.markdown("""
        <div style='color: var(--subtext1);'>
        ✨ **Smart Processing**
        - 🔍 URL Validation
        - 🧠 AI-Powered Metadata
        - 📱 QR Code Generation
        - 📦 Organized Export
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### 📋 CSV Format")
        st.markdown("""
        <div style='color: var(--subtext1); font-size: 0.9rem;'>
        Required: `url` column  
        Optional: `product_name`, `category`, `price`, `notes`
        
        ```csv
        url,product_name
        https://example.com,Product Name
        ```
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        st.markdown("""
        <div style='text-align: center; color: var(--overlay2); font-size: 0.8rem;'>
        Built with ❤️ using Catppuccin Mocha
        </div>
        """, unsafe_allow_html=True)

# Main functionality
def main():
    # Header Section
    st.markdown('<div class="main-header">AISEM-QR</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Transform URLs into organized, AI-enriched QR codes with semantic intelligence</div>', unsafe_allow_html=True)
    
    # Render sidebar
    render_sidebar()
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # File upload section - MOVED TO LEFT COLUMN
        st.markdown("### 📤 Upload Your CSV File")
        
        # Create example data for download
        example_data = {
            'url': [
                'https://github.com',
                'https://google.com',
                'https://streamlit.io'
            ],
            'product_name': [
                'GitHub Repository',
                'Google Search',
                'Streamlit Framework'
            ]
        }
        example_df = pd.DataFrame(example_data)
        
        csv_buffer = io.StringIO()
        example_df.to_csv(csv_buffer, index=False)
        
        # Download button in the main column
        st.download_button(
            label="📄 Download Example CSV",
            data=csv_buffer.getvalue(),
            file_name="example_urls.csv",
            mime="text/csv",
            use_container_width=True,
            key="example_csv_download"
        )
        
        with st.container():
            uploaded_file = st.file_uploader(
                "Drag and drop your CSV file here", 
                type=["csv"], 
                help="CSV file containing URLs and optional metadata",
                label_visibility="collapsed"
            )
        
        if uploaded_file is not None:
            try:
                # Read and display the CSV
                df = pd.read_csv(uploaded_file)
                
                with st.container():
                    st.markdown('<div class="success-card">', unsafe_allow_html=True)
                    st.success(f"✅ **{len(df)} URLs** loaded successfully!")
                    st.markdown('</div>', unsafe_allow_html=True)
                
                # Show preview
                with st.expander("📋 Data Preview", expanded=True):
                    st.dataframe(df.head(), use_container_width=True)
                
                # Validate CSV has required columns
                if 'url' not in df.columns:
                    with st.container():
                        st.markdown('<div class="error-card">', unsafe_allow_html=True)
                        st.error("❌ CSV must contain a `url` column")
                        st.markdown('</div>', unsafe_allow_html=True)
                    return
                
                # URL Validation Section
                st.markdown("### 🔍 URL Validation")
                validation_results = None
                valid_urls_mask = None
                
                with st.container():
                    if st.checkbox("Enable URL validation", value=True, help="Check URLs are accessible before generating QR codes"):
                        with st.spinner("🔄 Validating URLs... This may take a moment"):
                            try:
                                # Extract URLs from DataFrame
                                urls = df['url'].tolist()
                                
                                # Run validation
                                validation_results = asyncio.run(validate_urls_with_feedback(urls))
                                
                                # Analyze results
                                valid_count = sum(1 for r in validation_results if r['valid'])
                                invalid_count = len(validation_results) - valid_count
                                
                                # Show metrics in columns
                                col1, col2, col3 = st.columns(3)
                                with col1:
                                    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
                                    st.metric("Total URLs", len(urls))
                                    st.markdown('</div>', unsafe_allow_html=True)
                                with col2:
                                    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
                                    st.metric("✅ Valid", valid_count, delta=f"{valid_count}/{len(urls)}")
                                    st.markdown('</div>', unsafe_allow_html=True)
                                with col3:
                                    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
                                    st.metric("❌ Invalid", invalid_count, delta=f"-{invalid_count}", delta_color="inverse")
                                    st.markdown('</div>', unsafe_allow_html=True)
                                
                                # Show invalid URLs
                                invalid_urls = [r for r in validation_results if not r['valid']]
                                if invalid_urls:
                                    with st.expander("⚠️ Invalid URLs Details", expanded=True):
                                        st.markdown('<div class="warning-card">', unsafe_allow_html=True)
                                        st.warning(f"**{len(invalid_urls)} URLs will be skipped** during processing")
                                        for invalid in invalid_urls:
                                            st.write(f"• `{invalid['url']}` - _{invalid.get('error', 'Unknown error')}_")
                                        st.markdown('</div>', unsafe_allow_html=True)
                                
                                # Create mask for valid URLs
                                valid_urls_set = {r['url'] for r in validation_results if r['valid']}
                                valid_urls_mask = df['url'].isin(valid_urls_set)
                                
                                if invalid_count > 0:
                                    st.info(f"📝 **{valid_count} valid URLs** will be processed. **{invalid_count} invalid URLs** will be skipped.")
                                else:
                                    st.success("🎉 All URLs are valid and ready for processing!")
                                    
                            except Exception as e:
                                st.markdown('<div class="error-card">', unsafe_allow_html=True)
                                st.error(f"❌ Validation error: {str(e)}")
                                st.info("🔧 Continuing without validation...")
                                st.markdown('</div>', unsafe_allow_html=True)
                                valid_urls_mask = pd.Series([True] * len(df))
                
                # Processing Section
                st.markdown("### ⚙️ QR Code Generation")
                
                if st.button("🚀 Generate QR Code Bundle", type="primary", use_container_width=True):
                    with st.spinner("🔄 Processing URLs with AI... This may take a few moments"):
                        try:
                            # Prepare data for API
                            items = []
                            urls_to_process = df
                            
                            if valid_urls_mask is not None:
                                urls_to_process = df[valid_urls_mask]
                                if len(urls_to_process) == 0:
                                    st.markdown('<div class="error-card">', unsafe_allow_html=True)
                                    st.error("❌ No valid URLs to process. Please check your URLs and try again.")
                                    st.markdown('</div>', unsafe_allow_html=True)
                                    return
                            
                            for _, row in urls_to_process.iterrows():
                                item = {
                                    "url": row['url'],
                                    "product_name": row.get('product_name', None)
                                }
                                item = {k: v for k, v in item.items() if v is not None and pd.notna(v)}
                                items.append(item)
                            
                            # Show processing info
                            if valid_urls_mask is not None and len(urls_to_process) < len(df):
                                st.info(f"🔄 Processing **{len(items)} valid URLs** (skipping {len(df) - len(items)} invalid URLs)")
                            
                            # Call the FastAPI backend
                            api_url = "http://localhost:8000/generate-batch/"
                            payload = {"items": items}
                            
                            response = requests.post(api_url, json=payload)
                            
                            if response.status_code == 200:
                                # Success Section
                                st.markdown("### 📦 Download Your Results")
                                st.markdown('<div class="success-card">', unsafe_allow_html=True)
                                st.success("✅ **QR Code Bundle Generated Successfully!**")
                                st.markdown('</div>', unsafe_allow_html=True)
                                
                                # Download button with custom styling
                                st.download_button(
                                    label="📥 Download QR Code Bundle (ZIP)",
                                    data=response.content,
                                    file_name="qr_code_bundle.zip",
                                    mime="application/zip",
                                    use_container_width=True,
                                    key="download_btn"
                                )
                                
                                # Bundle contents
                                st.markdown("**Bundle Contents:**")
                                cols = st.columns(4)
                                with cols[0]:
                                    st.markdown("📷 QR Code Images")
                                with cols[1]:
                                    st.markdown("📊 metadata.csv")
                                with cols[2]:
                                    st.markdown("🔄 metadata.json")
                                with cols[3]:
                                    st.markdown("📈 processing_stats.json")
                                
                                if valid_urls_mask is not None and len(urls_to_process) < len(df):
                                    st.warning(f"ℹ️ Note: {len(df) - len(urls_to_process)} invalid URLs were skipped during processing.")
                                
                            else:
                                st.markdown('<div class="error-card">', unsafe_allow_html=True)
                                st.error(f"❌ Processing error: {response.text}")
                                st.markdown('</div>', unsafe_allow_html=True)
                                
                        except requests.exceptions.ConnectionError:
                            st.markdown('<div class="error-card">', unsafe_allow_html=True)
                            st.error("❌ **Connection Error**: Could not connect to the backend server.")
                            st.info("Make sure your FastAPI server is running on http://localhost:8000")
                            st.markdown('</div>', unsafe_allow_html=True)
                        except Exception as e:
                            st.markdown('<div class="error-card">', unsafe_allow_html=True)
                            st.error(f"❌ Unexpected error: {str(e)}")
                            st.markdown('</div>', unsafe_allow_html=True)
            
            except Exception as e:
                st.markdown('<div class="error-card">', unsafe_allow_html=True)
                st.error(f"❌ Error reading CSV file: {str(e)}")
                st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        # Right sidebar - Info and examples
        st.markdown("### 💡 Quick Start")
        
        with st.container():
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.markdown("""
            **Ready to get started?**
            
            Upload a CSV file with your URLs or use the example template provided on the left.
            """)
            
            # File uploader now in the right column
            st.markdown("---")
            st.markdown("**Or upload directly here:**")
            
            # Moved the file uploader to the right column
            uploaded_file_right = st.file_uploader(
                "Upload CSV", 
                type=["csv"], 
                help="CSV file containing URLs",
                key="uploader_right",
                label_visibility="collapsed"
            )
            
            if uploaded_file_right:
                st.info("File uploaded! Switch to the left column to process it.")
            
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Features list
        st.markdown("### ✨ Features")
        with st.container():
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.markdown("""
            🔍 **URL Validation**  
            🧠 **AI-Powered Metadata**  
            📱 **QR Code Generation**  
            📊 **Multiple Export Formats**  
            🎨 **Smart Organization**  
            ⚡ **Batch Processing**  
            """)
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Note about upload
        st.markdown("### 📝 Note")
        with st.container():
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.markdown("""
            You can upload files from either column. 
            The main processing happens in the left column where you'll see previews, validation results, and processing controls.
            """)
            st.markdown('</div>', unsafe_allow_html=True)

    # Empty state - handle both upload locations
    if uploaded_file is None and uploaded_file_right is None:
        with col1:
            with st.container():
                st.markdown('<div class="card">', unsafe_allow_html=True)
                st.info("""
                👆 **Get started by downloading the example CSV or uploading your own file!**
                
                Use the example to see the required format, then upload your own CSV with URLs.
                """)
                st.markdown('</div>', unsafe_allow_html=True)
    elif uploaded_file_right and not uploaded_file:
        # If file uploaded in right column but not in left
        st.info("💡 **Switch to the left column** to process the uploaded file.")

if __name__ == "__main__":
    main()