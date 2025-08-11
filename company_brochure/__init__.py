"""
Company Brochure Generator Package

A tool that generates professional company brochures from website content
using OpenAI's GPT models.
"""

from .scraper import WebsiteScraper
from .generator import BrochureGenerator
from .cli import main

__version__ = "1.0.0"
__author__ = "Manoj Mishra"
__email__ = "manojmishra.deb@gmail.com"

__all__ = ["WebsiteScraper", "BrochureGenerator", "main"]