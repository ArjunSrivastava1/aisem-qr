<h1>
  <img src="https://raw.githubusercontent.com/yourusername/aisem-qr/main/assets/icon.svg" alt="AISEM-QR" width="100">
</h1>

<h4>AI-powered semantic QR code generation system that transforms messy URLs into organized, intelligently-named QR codes with rich metadata.</h4>

<p>
  <a href="https://www.python.org"><img src="https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white" alt="Python Version"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-GPL_v2.0-blue.svg" alt="License"></a>
  <a href="https://github.com/yourusername/aisem-qr/releases"><img src="https://img.shields.io/github/v/release/yourusername/aisem-qr" alt="Release"></a>
</p>

<p>
  <a href="#-about">About</a> •
  <a href="#-features">Features</a> •
  <a href="#-quick-start">Quick Start</a> •
  <a href="#-usage">Usage</a> •
  <a href="#-output-examples">Examples</a> •
  <a href="#-architecture">Architecture</a> •
  <a href="#-contributing">Contributing</a>
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/yourusername/aisem-qr/main/assets/demo.gif" alt="Demo" width="800">
</p>

## 🎯 About

**AISEM-QR** is a system that solves the QR code organization problem and digital asset management using artificial intelligence and natural language processing. Traditional QR code generators produce files with cryptic names like `qrcode_123.png`, forcing you to maintain external spreadsheets to track what each code contains. AISEM-QR intelligently analyzes URLs, understands their semantic meaning, and generates organized QR codes with descriptive names and rich metadata.

Think of it as a smart assistant that transforms your messy URL collection into a professionally organized QR code library—complete with AI-generated descriptions, categories, and analytics.

## ✨ Features

| Category | Features |
|----------|----------|
| **🧠 AI Intelligence** | Zero-shot URL classification • Semantic understanding • Brand detection • Context-aware naming |
| **🔧 Core Functionality** | Batch URL processing • QR code generation • Multi-format export (CSV/JSON/Stats) • URL validation |
| **🎨 Professional Output** | Intelligent filenames • Rich metadata • Category tagging • Processing analytics • ZIP packaging |
| **⚡ Modern Stack** | FastAPI backend • Streamlit frontend • Catppuccin UI theme • Async processing • Docker ready |

## 🚀 Quick Start

### 📦 Installation
```bash
# Clone the repository
git clone https://github.com/yourusername/aisem-qr.git
cd aisem-qr

# Install dependencies
pip install -r requirements.txt

# Run the backend API
uvicorn app.main:app --reload

# In another terminal, run the frontend
streamlit run frontend.py
```

### 🐳 Docker Installation
```bash
# Build and run with Docker Compose
docker-compose up --build

# Access the application at http://localhost:8501
# API available at http://localhost:8000/docs
```

## 🎮 Usage

### Web Interface (Recommended)
1. **Access** `http://localhost:8501` in your browser
2. **Upload** a CSV file with URLs (see example format below)
3. **Validate** URLs automatically before processing
4. **Generate** AI-enriched QR codes with one click
5. **Download** organized ZIP bundle with all files

### CSV Format
```csv
url,product_name,category,notes
https://github.com/username/repo,GitHub Repository,Software,Main codebase
https://amazon.com/product/123,Wireless Headphones,Electronics,Noise cancelling
https://archive.org/details/book,Digital Archive,Education,Historical document
```

### API Usage
```python
import requests

# Single QR code generation
response = requests.post(
    "http://localhost:8000/generate-single/",
    json={"url": "https://github.com", "product_name": "GitHub Platform"}
)

# Batch processing
response = requests.post(
    "http://localhost:8000/generate-batch/",
    json={
        "items": [
            {"url": "https://example.com", "product_name": "Example Site"}
        ]
    }
)
```

## 📊 Output Examples

### Generated QR Code Files
```
qr_code_bundle.zip/
├── 📷 QR Code Images/
│   ├── github-repository-platform.png
│   ├── amazon-wireless-headphones.png
│   ├── archive-digital-collection.png
│   └── ...
├── 📊 metadata.csv
├── 🔄 metadata.json
└── 📈 processing_stats.json
```

### Metadata Output
**CSV Example:**
```csv
original_url,extracted_category,extracted_brand,ai_generated_filename,ai_generated_summary
https://github.com,software,GitHub,github-platform.png,GitHub Platform - software development platform
https://amazon.com/product/123,electronics,Amazon,amazon-wireless-headphones.png,Amazon Wireless Headphones - electronics product
```

**JSON Example:**
```json
{
  "original_url": "https://github.com",
  "extracted_category": "software",
  "extracted_brand": "GitHub",
  "ai_generated_filename": "github-platform.png",
  "ai_generated_summary": "GitHub Platform - software development platform",
  "ai_generated_tags": "qr-code, automated, development, programming, software"
}
```

### Analytics Report
```json
{
  "processing_summary": {
    "total_urls_processed": 87,
    "valid_urls_processed": 83,
    "invalid_urls_skipped": 4,
    "success_rate": "95.4%",
    "categories_distribution": {
      "software": 15,
      "electronics": 12,
      "education": 10,
      "social": 8,
      "e-commerce": 7
    },
    "unique_brands_identified": 18
  }
}
```

## 🏗️ Architecture

AISEM-QR follows a modern microservices architecture with clear separation of concerns:

```
aisem-qr/
├── 📁 app/                    # Backend FastAPI application
│   ├── main.py              # API endpoints & routing
│   ├── mock_llm.py          # AI metadata generation engine
│   ├── url_parser.py        # Enhanced URL semantic parser
│   ├── url_validator.py     # URL validation & accessibility checking
│   └── qr_generator.py      # QR code image generation
├── 📄 frontend.py           # Streamlit web interface
├── 📋 requirements.txt      # Python dependencies
└── 🐳 docker-compose.yml    # Container orchestration
```

### System Flow
```
1. User Upload → CSV with URLs
2. URL Validation → Filter dead/invalid links
3. AI Processing → Zero-shot classification + semantic analysis
4. Metadata Generation → Intelligent naming + tagging
5. QR Generation → Image creation with AI filenames
6. Multi-Format Export → CSV + JSON + Analytics
7. ZIP Packaging → Single downloadable bundle
```

### Key Design Principles:
1. **AI-Human Hybrid**: Combines zero-shot learning with rule-based enhancement
2. **Privacy First**: All processing happens locally, no external API calls
3. **Scalable Pipeline**: Async processing for batch operations
4. **Professional Output**: Enterprise-ready data formats and analytics

## 🔧 Development

### Setting Up Development Environment
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install development dependencies
pip install -r requirements-dev.txt

# Run tests
pytest tests/

# Check code quality
black .  # Auto-format
flake8   # Linting
mypy .   # Type checking
```

## 🤝 Contributing

We welcome contributions from the community! Here's how you can help:

1. **Fork** the repository
2. **Clone** your fork: `git clone https://github.com/your-username/aisem-qr`
3. **Create a feature branch**: `git checkout -b feature/amazing-feature`
4. **Commit changes**: Follow conventional commit guidelines
5. **Push to your branch**: `git push origin feature/amazing-feature`
6. **Open a Pull Request**

### Development Guidelines:
- Follow existing code style and architecture patterns
- Write tests for new functionality
- Update documentation for any changes
- Use descriptive commit messages
- Ensure backward compatibility for API changes

See [CONTRIBUTING.md](CONTRIBUTING.md) for detailed guidelines.

## 📄 License

This project is licensed under the GPL v2.0 License - see the [LICENSE](LICENSE) file for details.

---

<p align="center">
  Built with ❤️ by <a href="https://github.com/ArjunSrivastava1">Arjun Srivastava</a>
  <br>
  <sub>Making QR code management intelligent, one URL at a time</sub>
</p>
