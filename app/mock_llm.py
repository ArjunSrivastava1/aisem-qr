# app/mock_llm.py
import re
from app.url_parser import EnhancedURLParser

class EnhancedMockAI:
    def __init__(self):
        self.parser = EnhancedURLParser()
        self.summary_templates = [
            "High-quality {category} resource: {product_name}",
            "Excellent {brand} {category} for your needs",
            "Premium {category} offering great value",
            "Reliable {category} service from {brand}",
            "Popular {category} platform for {product_name}"
        ]
        
        self.tag_templates = {
            'electronics': ['tech', 'gadget', 'electronic', 'innovation', 'device'],
            'clothing': ['fashion', 'wearable', 'style', 'apparel', 'clothing'],
            'books': ['reading', 'literature', 'education', 'knowledge', 'books'],
            'home': ['furniture', 'decor', 'living', 'household', 'home'],
            'software': ['development', 'programming', 'code', 'tech', 'software'],
            'entertainment': ['streaming', 'media', 'entertainment', 'video', 'music'],
            'social': ['networking', 'social', 'community', 'communication', 'media'],
            'jobs': ['employment', 'career', 'professional', 'hiring', 'jobs'],
            'travel': ['accommodation', 'travel', 'vacation', 'booking', 'hotel'],
            'food': ['restaurant', 'delivery', 'food', 'meal', 'dining'],
            'cloud': ['hosting', 'cloud', 'server', 'infrastructure', 'tech'],
            'education': ['learning', 'education', 'knowledge', 'research', 'academic'],
            'general': ['online', 'web', 'digital', 'resource', 'service']
        }

    def generate_metadata(self, url: str, existing_product_name: str = None) -> dict:
        """Generate enhanced metadata using the improved URL parser"""
        
        # Use provided product name or extract from URL
        if existing_product_name and existing_product_name.strip():
            product_name = existing_product_name
            parsed_data = self.parser.parse_url(url)
            # Keep the provided name but use other parsed data
            parsed_data['product_name'] = product_name
        else:
            # Extract everything from URL
            parsed_data = self.parser.parse_url(url)
            product_name = parsed_data['product_name']

        # Generate enhanced filename
        filename = self._generate_filename(product_name, parsed_data['brand'])
        
        # Generate intelligent summary
        summary = self._generate_summary(parsed_data)
        
        # Generate relevant tags
        tags = self._generate_tags(parsed_data)

        return {
            "ai_generated_filename": filename,
            "ai_generated_summary": summary,
            "ai_generated_tags": tags,
            "extracted_category": parsed_data['category'],
            "extracted_brand": parsed_data['brand'],
            "extracted_price_range": parsed_data['price_range']
        }

    def _generate_filename(self, product_name: str, brand: str) -> str:
        """Generate clean, descriptive filename"""
        # Clean the product name
        clean_name = product_name.lower()
        clean_name = re.sub(r'[^a-z0-9\s-]', '', clean_name)  # Remove special chars
        clean_name = re.sub(r'\s+', '-', clean_name.strip())  # Spaces to hyphens
        
        # Ensure reasonable length
        if len(clean_name) > 40:
            clean_name = clean_name[:40]
            
        filename = f"{clean_name}.png"
        
        # Add brand if available and not unknown
        if brand.lower() != 'unknown':
            brand_clean = brand.lower().replace(' ', '-')
            filename = f"{brand_clean}-{filename}"
            
        return filename

    def _generate_summary(self, parsed_data: dict) -> str:
        """Generate intelligent summary based on parsed data"""
        category = parsed_data['category'].lower()
        product_name = parsed_data['product_name']
        brand = parsed_data['brand']
        
        # Create context-aware summary
        if brand != 'Unknown':
            if category in ['software', 'cloud']:
                return f"{brand} {product_name} - {category} development platform"
            elif category in ['electronics']:
                return f"{brand} {product_name} - {category} device"
            elif category in ['entertainment']:
                return f"{brand} {product_name} - {category} streaming service"
            else:
                return f"{brand} {product_name} - {category} service"
        else:
            if category in ['software', 'cloud']:
                return f"{product_name} - {category} platform"
            else:
                return f"{product_name} - {category} resource"

    def _generate_tags(self, parsed_data: dict) -> str:
        """Generate relevant tags based on category and brand"""
        base_tags = ['qr-code', 'automated', 'digital']
        category = parsed_data['category'].lower()
        
        # Add category-specific tags
        if category in self.tag_templates:
            base_tags.extend(self.tag_templates[category])
        else:
            base_tags.extend(self.tag_templates['general'])
        
        # Add brand tag if known
        if parsed_data['brand'] != 'Unknown':
            base_tags.append(parsed_data['brand'].lower())
            
        # Add price range tag if specified
        if parsed_data['price_range'] != 'Not specified':
            base_tags.append(parsed_data['price_range'].lower())
            
        # Remove duplicates and limit to 8 tags
        unique_tags = list(dict.fromkeys(base_tags))[:8]
        return ', '.join(unique_tags)

# Main function to be used by your API
def generate_metadata(url: str, product_name: str = None) -> dict:
    ai = EnhancedMockAI()
    return ai.generate_metadata(url, product_name)

# Test function
def test_mock_ai():
    """Test the enhanced mock AI"""
    ai = EnhancedMockAI()
    
    test_cases = [
        "https://github.com/username/repo/pull/123",
        "https://booking.com/hotel/marriott-new-york",
        "https://aws.amazon.com/console/home",
        "https://netflix.com/title/oppenheimer"
    ]
    
    print("=== Enhanced Mock AI Test ===")
    for url in test_cases:
        result = ai.generate_metadata(url)
        print(f"URL: {url}")
        print(f"Filename: {result['ai_generated_filename']}")
        print(f"Summary: {result['ai_generated_summary']}")
        print(f"Tags: {result['ai_generated_tags']}")
        print(f"Category: {result['extracted_category']}")
        print(f"Brand: {result['extracted_brand']}")
        print("---")

if __name__ == "__main__":
    test_mock_ai()