"""
Website Scraper Module

Handles the scraping and parsing of company websites.
"""

import requests
from bs4 import BeautifulSoup
from typing import List
from .config import REQUEST_TIMEOUT, USER_AGENT, ELEMENTS_TO_REMOVE


class WebsiteScraper:
    """A utility class to scrape and parse website content."""

    def __init__(self, url: str):
        """
        Initialize the scraper with a URL.

        Args:
            url: The website URL to scrape
        """
        self.url = url
        self.headers = {
            "User-Agent": USER_AGENT
        }
        self._scrape_website()

    def _scrape_website(self):
        """Scrape the website and extract content."""
        try:
            response = requests.get(self.url, headers=self.headers, timeout=REQUEST_TIMEOUT)
            response.raise_for_status()
            self.body = response.content
            self._parse_content()
        except requests.RequestException as e:
            raise Exception(f"Failed to scrape website {self.url}: {e}")

    def _parse_content(self):
        """Parse the HTML content and extract text and links."""
        soup = BeautifulSoup(self.body, 'html.parser')
        self.title = soup.title.string if soup.title else "No title found"

        if soup.body:
            # Remove irrelevant elements
            for irrelevant in soup.body(ELEMENTS_TO_REMOVE):
                irrelevant.decompose()
            self.text = soup.body.get_text(separator="\n", strip=True)
        else:
            self.text = ""

        # Extract links
        links = [link.get('href') for link in soup.find_all('a')]
        self.links = [link for link in links if link]

    def get_contents(self) -> str:
        """
        Return formatted content.

        Returns:
            Formatted string containing title and text content
        """
        return f"Webpage Title:\n{self.title}\nWebpage Contents:\n{self.text}\n\n"

    def get_links(self) -> List[str]:
        """
        Get all links found on the website.

        Returns:
            List of URLs found on the website
        """
        return self.links