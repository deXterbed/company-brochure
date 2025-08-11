# Company Brochure Generator

A powerful Python tool that automatically generates professional company brochures by scraping company websites and using OpenAI's GPT models to create comprehensive, well-structured marketing materials.

## Features

- **Automatic Website Scraping**: Intelligently scrapes company websites and extracts relevant content
- **Smart Link Discovery**: Uses AI to identify and scrape relevant pages (About, Careers, Company info, etc.)
- **Professional Brochure Generation**: Creates markdown-formatted brochures suitable for customers, investors, and recruits
- **Streaming Output**: Real-time generation with streaming output option
- **CLI Interface**: Easy-to-use command-line interface
- **Flexible Output**: Save to file or display in terminal
- **Multiple Model Support**: Works with various OpenAI GPT models

## Installation

### Prerequisites

- Python 3.7 or higher
- OpenAI API key

### Setup

1. **Clone the repository**:

   ```bash
   git clone <repository-url>
   cd company_brochure
   ```

2. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your OpenAI API key**:

   ```bash
   # Option 1: Create a .env file
   echo "OPENAI_API_KEY=your_api_key_here" > .env

   # Option 2: Set environment variable
   export OPENAI_API_KEY="your_api_key_here"
   ```

## Usage

### Basic Usage

Generate a brochure for a company:

```bash
python run.py "Anthropic" "https://www.anthropic.com/"
```

### Advanced Usage

**Save output to file**:

```bash
python run.py "OpenAI" "https://openai.com/" --output brochure.md
```

**Stream output in real-time**:

```bash
python run.py "Google" "https://google.com/" --stream
```

**Use a different OpenAI model**:

```bash
python run.py "Microsoft" "https://microsoft.com/" --model gpt-4
```

**Specify API key directly**:

```bash
python run.py "Apple" "https://apple.com/" --api-key "sk-your-key-here"
```

### Command Line Options

| Option      | Short | Description                                |
| ----------- | ----- | ------------------------------------------ |
| `--output`  | `-o`  | Save output to specified file              |
| `--stream`  | `-s`  | Stream output in real-time                 |
| `--model`   | `-m`  | OpenAI model to use (default: gpt-4o-mini) |
| `--api-key` |       | OpenAI API key (optional if set in env)    |

## Examples

### Example 1: Basic Brochure Generation

```bash
python run.py "Tesla" "https://www.tesla.com/"
```

**Output**: Generates a comprehensive brochure including:

- Company overview and mission
- Product information
- Customer base
- Career opportunities
- Contact information

### Example 2: Save to File with Streaming

```bash
python run.py "Netflix" "https://netflix.com/" --stream --output netflix_brochure.md
```

### Example 3: Using Different Model

```bash
python run.py "SpaceX" "https://spacex.com/" --model gpt-4 --output spacex_brochure.md
```

## How It Works

1. **Website Scraping**: The tool scrapes the main company website using BeautifulSoup
2. **Link Discovery**: AI analyzes all links on the page to identify relevant sub-pages (About, Careers, etc.)
3. **Content Extraction**: Scrapes content from relevant sub-pages
4. **Brochure Generation**: Uses OpenAI's GPT model to create a professional brochure from the collected content
5. **Output**: Delivers the brochure in markdown format

## Project Structure

```
company_brochure/
├── run.py              # Main script with CLI interface
├── README.md           # This file
├── requirements.txt    # Python dependencies
├── .env               # Environment variables (create this)
└── .gitignore         # Git ignore file
```

## Dependencies

- `openai`: OpenAI API client
- `requests`: HTTP library for web scraping
- `beautifulsoup4`: HTML parsing
- `python-dotenv`: Environment variable management

## Configuration

### Environment Variables

- `OPENAI_API_KEY`: Your OpenAI API key (required)

### Supported Models

- `gpt-4o-mini` (default)
- `gpt-4o`
- `gpt-4`
- `gpt-3.5-turbo`

## Error Handling

The tool includes comprehensive error handling for:

- Invalid API keys
- Network connectivity issues
- Website access problems
- Rate limiting
- Invalid URLs

## Limitations

- Requires OpenAI API credits
- Depends on website accessibility and structure
- Content quality depends on the source website
- Some websites may block automated scraping

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

If you encounter any issues or have questions:

1. Check the error messages for troubleshooting hints
2. Ensure your OpenAI API key is valid and has sufficient credits
3. Verify the target website is accessible
4. Open an issue on the repository

## Roadmap

- [ ] Support for multiple output formats (PDF, HTML)
- [ ] Batch processing for multiple companies
- [ ] Custom brochure templates
- [ ] Integration with other AI providers
- [ ] Web interface
- [ ] Docker containerization
