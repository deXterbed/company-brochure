"""
Configuration Module

Centralized configuration settings for the Company Brochure Generator.
"""

import os
from typing import Dict, Any

# Default OpenAI model
DEFAULT_MODEL = "gpt-4o-mini"

# Supported OpenAI models
SUPPORTED_MODELS = [
    "gpt-4o-mini",
    "gpt-4o",
    "gpt-4",
    "gpt-3.5-turbo"
]

# Content limits
MAX_CONTENT_LENGTH = 5000

# Request timeout (seconds)
REQUEST_TIMEOUT = 30

# User agent for web scraping
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36"

# System prompts
LINK_SYSTEM_PROMPT = """You are provided with a list of links found on a webpage.
You are able to decide which of the links would be most relevant to include in a brochure about the company,
such as links to an About page, or a Company page, or Careers/Jobs pages.
You should respond in JSON as in this example:
{
    "links": [
        {"type": "about page", "url": "https://full.url/goes/here/about"},
        {"type": "careers page", "url": "https://another.full.url/careers"}
    ]
}"""

BROCHURE_SYSTEM_PROMPT = """You are an assistant that analyzes the contents of several relevant pages from a company website
and creates a short brochure about the company for prospective customers, investors and recruits. Respond in markdown.
Include details of company culture, customers and careers/jobs if you have the information."""

# HTML elements to remove during scraping
ELEMENTS_TO_REMOVE = ["script", "style", "img", "input"]

# File encoding
FILE_ENCODING = "utf-8"


def get_api_key() -> str:
    """
    Get the OpenAI API key from environment variables.

    Returns:
        OpenAI API key

    Raises:
        ValueError: If API key is not found
    """
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        raise ValueError("OpenAI API key is required. Set OPENAI_API_KEY environment variable.")
    return api_key


def validate_api_key(api_key: str) -> bool:
    """
    Validate the format of an OpenAI API key.

    Args:
        api_key: The API key to validate

    Returns:
        True if valid, False otherwise
    """
    return api_key.startswith('sk-') and len(api_key) > 10


def get_default_headers() -> Dict[str, str]:
    """
    Get default headers for web requests.

    Returns:
        Dictionary of default headers
    """
    return {
        "User-Agent": USER_AGENT
    }


def get_config() -> Dict[str, Any]:
    """
    Get the complete configuration dictionary.

    Returns:
        Dictionary containing all configuration settings
    """
    return {
        "default_model": DEFAULT_MODEL,
        "supported_models": SUPPORTED_MODELS,
        "max_content_length": MAX_CONTENT_LENGTH,
        "request_timeout": REQUEST_TIMEOUT,
        "user_agent": USER_AGENT,
        "file_encoding": FILE_ENCODING,
        "elements_to_remove": ELEMENTS_TO_REMOVE
    }