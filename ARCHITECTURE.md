# Company Brochure Generator - Architecture

This document explains the modular architecture of the Company Brochure Generator.

## Overview

The project has been refactored from a single monolithic file into a well-structured Python package with clear separation of concerns. This makes the code more maintainable, testable, and easier to understand.

## Package Structure

```
company_brochure/
├── company_brochure/          # Main package directory
│   ├── __init__.py           # Package initialization and exports
│   ├── scraper.py            # Website scraping functionality
│   ├── generator.py          # AI-powered brochure generation
│   ├── cli.py                # Command-line interface
│   ├── config.py             # Configuration and constants
│   └── __main__.py           # Module execution entry point
├── run.py                    # Main entry point (backward compatibility)
├── example.py                # Usage examples
├── README.md                 # Project documentation
├── requirements.txt          # Python dependencies
├── setup.py                  # Package setup
└── ARCHITECTURE.md           # This file
```

## Module Responsibilities

### 1. `company_brochure/__init__.py`

- **Purpose**: Package initialization and public API
- **Exports**: Main classes and functions for external use
- **Key Functions**:
  - Exports `WebsiteScraper`, `BrochureGenerator`, and `main`
  - Defines package metadata (version, author, etc.)

### 2. `company_brochure/config.py`

- **Purpose**: Centralized configuration management
- **Responsibilities**:
  - Define constants (API endpoints, timeouts, etc.)
  - System prompts for AI interactions
  - Configuration validation functions
  - Environment variable handling
- **Key Constants**:
  - `DEFAULT_MODEL`: Default OpenAI model
  - `SUPPORTED_MODELS`: List of supported models
  - `MAX_CONTENT_LENGTH`: Content truncation limit
  - `REQUEST_TIMEOUT`: HTTP request timeout
  - `LINK_SYSTEM_PROMPT`: AI prompt for link analysis
  - `BROCHURE_SYSTEM_PROMPT`: AI prompt for brochure generation

### 3. `company_brochure/scraper.py`

- **Purpose**: Website scraping and content extraction
- **Responsibilities**:
  - HTTP requests to websites
  - HTML parsing with BeautifulSoup
  - Content cleaning and text extraction
  - Link discovery
- **Key Class**: `WebsiteScraper`
  - `__init__(url)`: Initialize scraper with URL
  - `get_contents()`: Return formatted content
  - `get_links()`: Return discovered links
  - `_scrape_website()`: Internal scraping logic
  - `_parse_content()`: Internal content parsing

### 4. `company_brochure/generator.py`

- **Purpose**: AI-powered brochure generation
- **Responsibilities**:
  - OpenAI API integration
  - Content analysis and link relevance
  - Brochure generation with AI
  - Streaming output support
- **Key Class**: `BrochureGenerator`
  - `__init__(api_key, model)`: Initialize with API credentials
  - `get_relevant_links(website)`: AI-powered link analysis
  - `get_all_details(url)`: Collect content from all relevant pages
  - `create_brochure(company_name, url, output_file)`: Generate brochure
  - `stream_brochure(company_name, url, output_file)`: Stream generation

### 5. `company_brochure/cli.py`

- **Purpose**: Command-line interface
- **Responsibilities**:
  - Argument parsing and validation
  - User interaction
  - Error handling and user feedback
- **Key Functions**:
  - `create_parser()`: Configure argument parser
  - `validate_args(args)`: Validate command-line arguments
  - `main()`: Main CLI entry point

### 6. `company_brochure/__main__.py`

- **Purpose**: Module execution entry point
- **Responsibilities**:
  - Enable `python -m company_brochure` execution
  - Forward to CLI main function

## Data Flow

1. **CLI Input** → `cli.py` validates arguments
2. **Generator Initialization** → `generator.py` sets up OpenAI client
3. **Website Scraping** → `scraper.py` extracts content and links
4. **Link Analysis** → `generator.py` uses AI to identify relevant pages
5. **Content Collection** → `scraper.py` scrapes additional pages
6. **Brochure Generation** → `generator.py` uses AI to create brochure
7. **Output** → CLI handles file output or terminal display

## Configuration Management

All configuration is centralized in `config.py`:

- **Constants**: Timeouts, limits, user agents
- **Prompts**: AI system prompts for different tasks
- **Validation**: API key validation, model validation
- **Environment**: Environment variable handling

## Error Handling

Each module has appropriate error handling:

- **Scraper**: Network errors, parsing errors
- **Generator**: API errors, content processing errors
- **CLI**: Validation errors, user interruption
- **Config**: Environment variable errors

## Benefits of This Architecture

### 1. **Separation of Concerns**

- Each module has a single, well-defined responsibility
- Easy to understand what each part does
- Changes to one module don't affect others

### 2. **Maintainability**

- Code is organized logically
- Easy to find and fix issues
- Simple to add new features

### 3. **Testability**

- Each module can be tested independently
- Clear interfaces between modules
- Easy to mock dependencies

### 4. **Reusability**

- Modules can be imported and used separately
- CLI and programmatic interfaces available
- Easy to extend functionality

### 5. **Configuration Management**

- All settings in one place
- Easy to modify behavior
- Environment-specific configuration

## Usage Patterns

### 1. **CLI Usage**

```bash
python run.py "Company" "https://company.com/"
python -m company_brochure "Company" "https://company.com/"
```

### 2. **Programmatic Usage**

```python
from company_brochure import BrochureGenerator
generator = BrochureGenerator()
brochure = generator.create_brochure("Company", "https://company.com/")
```

### 3. **Module-Specific Usage**

```python
from company_brochure.scraper import WebsiteScraper
from company_brochure.generator import BrochureGenerator
from company_brochure.config import get_config
```

## Future Enhancements

This architecture makes it easy to add:

- **New AI Providers**: Add new generator classes
- **Different Output Formats**: Add new output modules
- **Web Interface**: Add web framework integration
- **Batch Processing**: Add batch processing modules
- **Custom Templates**: Add template management
- **Caching**: Add caching layer
- **Testing**: Add comprehensive test suite
