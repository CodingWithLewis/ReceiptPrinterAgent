# Receipt Printer Task Manager

A Python-based task management system that prints tasks to a thermal receipt printer and integrates with various services.

## Features

- Print tasks to thermal receipt printers
- Extract tasks from Gmail automatically
- AI-powered task parsing and prioritization
- Duplicate detection using vector embeddings
- Integration with multiple services (Gmail, Slack, Calendar, Notion) via Arcade.dev

## Installation

```bash
# Clone the repository
git clone https://github.com/CodingWithLewis/ReceiptPrinterAgent
cd receipt-printer-tasks

# Install dependencies
pip install -r requirements.txt

# Validate setup and create .env template
python setup_validation.py

# Edit .env with your API keys
# (A template will be created automatically)
```

## Configuration

Required environment variables:
- `ARCADE_API_KEY` - Get from [arcade.dev](https://arcade.dev)
- `OPENAI_API_KEY` - OpenAI API key
- `TURSO_DATABASE_URL` - Database URL (optional, uses local SQLite by default)
- `TURSO_AUTH_TOKEN` - Database auth token (if using Turso)

## Usage

### Validate setup (recommended first step)
```bash
python setup_validation.py
```

### Create a task from text
```bash
python main.py
```

### Extract tasks from Gmail
```bash
python agent.py
```

### Use Arcade tools
```bash
python tools.py
```

### Setup database
```bash
python setup_database.py
```

## Requirements

- Python 3.8+
- Thermal receipt printer (USB) - optional
- API keys for OpenAI and Arcade.dev

### Dependencies

**Required:**
- `openai` - AI task processing
- `python-dotenv` - Environment configuration
- `pydantic` - Data validation
- `agents` & `arcadepy` - AI agent framework
- `libsql-experimental` - Database connectivity

**Optional (for enhanced features):**
- `reportlab` - PDF generation
- `Pillow` - Image processing
- `python-escpos` - Thermal printer support
- `imgkit` + `wkhtmltopdf` - HTML to image conversion
- `selenium` - Web-based image generation
- `pdf2image` - PDF to image conversion

The setup validation script will check all dependencies and provide installation guidance.

## License

MIT License - see LICENSE file for details.