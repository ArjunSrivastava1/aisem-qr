# app/url_parser_enhanced.py
import re
from urllib.parse import urlparse, unquote
from typing import Dict, List

class EnhancedURLParser:
    def __init__(self):
        # Expanded category keywords with better coverage
        self.category_keywords = {
            'electronics': ['phone', 'laptop', 'tablet', 'camera', 'tv', 'headphone', 'charger', 
                           'electronic', 'tech', 'iphone', 'samsung', 'galaxy', 'surface', 'dell', 
                           'inspiron', 'playstation', 'console', 'device', 'smartphone', 'computer'],
            'clothing': ['shirt', 'pants', 'dress', 'shoe', 'jacket', 'jeans', 'sweater', 'fashion', 
                        'wear', 'nike', 'adidas', 't-shirt', 'force', 'ultraboost', 'apparel', 'outfit'],
            'books': ['book', 'novel', 'textbook', 'author', 'publisher', 'read', 'literature', 
                     'barnes', 'noble', 'story', 'chapter', 'page'],
            'home': ['furniture', 'decor', 'kitchen', 'garden', 'bed', 'sofa', 'home', 'house', 
                    'ikea', 'malm', 'tool', 'chest', 'husky', 'dewalt', 'drill', 'appliance'],
            'software': ['github', 'gitlab', 'stackoverflow', 'code', 'programming', 'developer',
                        'repository', 'pull', 'issue', 'commit', 'software', 'api', 'framework'],
            'entertainment': ['movie', 'theatre', 'ticket', 'netflix', 'spotify', 'youtube', 
                             'video', 'album', 'music', 'stream', 'watch', 'show', 'film'],
            'social': ['facebook', 'twitter', 'instagram', 'linkedin', 'tiktok', 'reddit',
                      'discord', 'whatsapp', 'telegram', 'signal', 'social', 'profile', 'post'],
            'jobs': ['job', 'career', 'linkedin', 'indeed', 'glassdoor', 'monster', 'employment',
                    'hire', 'recruit', 'position', 'application'],
            'travel': ['hotel', 'travel', 'expedia', 'booking', 'airbnb', 'tripadvisor', 'marriott',
                      'flight', 'vacation', 'reservation', 'trip'],
            'food': ['restaurant', 'food', 'mcdonalds', 'doordash', 'ubereats', 'grubhub',
                    'delivery', 'meal', 'dining', 'menu'],
            'cloud': ['aws', 'azure', 'google.cloud', 'digitalocean', 'heroku', 'vercel', 'netlify',
                     'server', 'hosting', 'deploy', 'instance'],
            'education': ['wiki', 'wikipedia', 'wiktionary', 'archive', 'documentation', 'tutorial',
                         'learn', 'course', 'study', 'academic']
        }
        
        # Enhanced brand patterns
        self.brand_patterns = [
            # Domain-based brands
            r'\.(apple|samsung|nike|adidas|microsoft|dell|sony|playstation|surface|hm|zara|ikea|marriott|netflix|spotify|reddit|youtube|twitter|instagram|facebook|tiktok|discord|whatsapp|telegram|signal|slack|notion|figma|canva|trello|asana|salesforce|hubspot|aws|azure|digitalocean|heroku|vercel|netlify|github|gitlab|bitbucket|codeberg|wikipedia|wiktionary|archive)\.',
            # Path-based brands
            r'/(apple|samsung|nike|adidas|microsoft|dell|sony|playstation|github|gitlab|netflix|spotify)/',
            r'product/([a-z]+)-',
            r'brand[=_-]([a-z]+)',
        ]
        
        # Domain to category mapping for clear cases
        self.domain_categories = {
            'amazon.com': 'electronics', 'ebay.com': 'electronics', 'bestbuy.com': 'electronics',
            'github.com': 'software', 'gitlab.com': 'software', 'stackoverflow.com': 'software',
            'netflix.com': 'entertainment', 'youtube.com': 'entertainment', 'spotify.com': 'entertainment',
            'linkedin.com': 'jobs', 'indeed.com': 'jobs', 'glassdoor.com': 'jobs',
            'doordash.com': 'food', 'ubereats.com': 'food', 'grubhub.com': 'food',
            'expedia.com': 'travel', 'booking.com': 'travel', 'airbnb.com': 'travel',
            'archive.org': 'education', 'wikipedia.org': 'education', 'wiktionary.org': 'education',
            'aws.amazon.com': 'cloud', 'azure.com': 'cloud', 'digitalocean.com': 'cloud'
        }
        
        # Domain to brand mapping
        self.domain_brands = {
            'apple.com': 'Apple', 'samsung.com': 'Samsung', 'nike.com': 'Nike', 'adidas.com': 'Adidas',
            'microsoft.com': 'Microsoft', 'dell.com': 'Dell', 'github.com': 'GitHub', 'gitlab.com': 'GitLab',
            'netflix.com': 'Netflix', 'spotify.com': 'Spotify', 'reddit.com': 'Reddit',
            'youtube.com': 'YouTube', 'twitter.com': 'Twitter', 'instagram.com': 'Instagram',
            'facebook.com': 'Facebook', 'tiktok.com': 'TikTok', 'discord.com': 'Discord'
        }
        
        # Common words to exclude from product names
        self.stop_words = {'www', 'com', 'org', 'net', 'io', 'co', 'us', 'en', 'html', 'php', 'asp', 
                          'jsp', 'pdf', 'doc', 'xml', 'json', 'aspx', 'jspx', 'do', 'action'}

    def extract_product_name(self, url: str) -> str:
        """Enhanced product name extraction with better cleaning"""
        try:
            parsed = urlparse(url)
            domain = parsed.netloc.lower()
            path = unquote(parsed.path)
            
            # Remove query parameters and fragments
            clean_url = url.split('?')[0].split('#')[0]
            
            # Get meaningful path parts
            path_parts = [part for part in path.split('/') 
                         if part and not part.isdigit() and part not in self.stop_words]
            
            if path_parts:
                # Try to find the most descriptive part
                for part in reversed(path_parts):
                    clean_part = self.clean_text(part)
                    if clean_part and len(clean_part) > 2 and clean_part != 'Product':
                        # Avoid generic names
                        if clean_part.lower() not in ['product', 'item', 'page', 'view']:
                            return clean_part
                
                # Fallback to last part
                return self.clean_text(path_parts[-1])
                
        except Exception as e:
            print(f"Error extracting product name from {url}: {e}")
        
        # Final fallback - extract from domain
        try:
            domain_name = domain.replace('www.', '').split('.')[0]
            if domain_name not in self.stop_words:
                return domain_name.title() + " Resource"
        except:
            pass
            
        return "Web Resource"

    def clean_text(self, text: str) -> str:
        """Advanced text cleaning for product names"""
        if not text:
            return "Product"
            
        # Remove file extensions and parameters
        text = re.sub(r'\.(html|php|asp|jsp|png|jpg|jpeg|gif|pdf|doc|xls)$', '', text)
        text = re.sub(r'[\?&=].*$', '', text)
        
        # Replace separators with spaces
        text = re.sub(r'[-_.+]', ' ', text)
        
        # Remove special characters but keep letters, numbers, and spaces
        text = re.sub(r'[^a-zA-Z0-9\s]', ' ', text)
        
        # Remove extra spaces and title case
        text = ' '.join([word for word in text.split() if word.lower() not in self.stop_words])
        text = ' '.join(text.split()).title()
        
        return text.strip() or "Product"

    def extract_category(self, url: str, product_name: str) -> str:
        """Enhanced category detection with domain priority"""
        try:
            domain = urlparse(url).netloc.lower()
            
            # 1. Check domain-specific categories first
            for domain_key, category in self.domain_categories.items():
                if domain_key in domain:
                    return category.title()
            
            # 2. Check keywords in URL and product name
            text = f"{url} {product_name}".lower()
            
            for category, keywords in self.category_keywords.items():
                if any(keyword in text for keyword in keywords):
                    return category.title()
                    
        except Exception as e:
            print(f"Error extracting category from {url}: {e}")
        
        return "General"

    def extract_price_range(self, url: str) -> str:
        """Enhanced price range detection"""
        try:
            # Look for realistic price patterns
            price_patterns = [
                r'[/_-](\d{2,5})[/_-]',  # /product-199-99/
                r'-(\d{2,4})[.-]',       # -199.99 or -199-
                r'price[_-]?(\d{2,4})',  # price-199 or price_199
                r'\$(\d{2,4})',          # $199
            ]
            
            for pattern in price_patterns:
                matches = re.findall(pattern, url)
                if matches:
                    price = int(matches[0])
                    # Only consider realistic price ranges
                    if 5 <= price <= 5000:
                        if price < 25: 
                            return "Budget"
                        elif price < 100: 
                            return "Mid-range"
                        else: 
                            return "Premium"
        except Exception as e:
            print(f"Error extracting price range from {url}: {e}")
        
        return "Not specified"

    def extract_brand(self, url: str) -> str:
        """Enhanced brand extraction"""
        try:
            domain = urlparse(url).netloc.lower()
            
            # 1. Check domain-specific brands
            for domain_key, brand in self.domain_brands.items():
                if domain_key in domain:
                    return brand
            
            # 2. Check brand patterns in URL
            for pattern in self.brand_patterns:
                matches = re.findall(pattern, url.lower())
                if matches:
                    brand = matches[0]
                    return brand.title()
                    
        except Exception as e:
            print(f"Error extracting brand from {url}: {e}")
        
        return "Unknown"

    def parse_url(self, url: str) -> Dict[str, str]:
        """Main method to parse URL and extract all information"""
        try:
            product_name = self.extract_product_name(url)
            category = self.extract_category(url, product_name)
            brand = self.extract_brand(url)
            price_range = self.extract_price_range(url)
            
            return {
                'product_name': product_name,
                'category': category,
                'price_range': price_range,
                'brand': brand,
                'notes': f"Enhanced parsing: {category}"
            }
        except Exception as e:
            print(f"Error parsing URL {url}: {e}")
            return {
                'product_name': "Web Resource",
                'category': "General",
                'price_range': "Not specified",
                'brand': "Unknown",
                'notes': f"Enhanced parsing failed: {str(e)}"
            }

# Test the enhanced parser
def test_enhanced_parser():
    """Test the enhanced parser with problematic URLs"""
    parser = EnhancedURLParser()
    
    test_urls = [
        "https://github.com/username/repository-name/pull/123",
        "https://booking.com/hotel/us/marriott-new-york.html?aid=123456",
        "https://aws.amazon.com/console/home?state=hashArgs%23&isauthcode=true",
        "https://netflix.com/title/12345678",
        "https://linkedin.com/jobs/view/1234567890/",
        "https://archive.org/details/collection-name/item-identifier"
    ]
    
    print("=== Enhanced Parser Test Results ===")
    for url in test_urls:
        result = parser.parse_url(url)
        print(f"URL: {url}")
        print(f"Product: {result['product_name']}")
        print(f"Category: {result['category']}")
        print(f"Brand: {result['brand']}")
        print(f"Price: {result['price_range']}")
        print("---")

if __name__ == "__main__":
    test_enhanced_parser()