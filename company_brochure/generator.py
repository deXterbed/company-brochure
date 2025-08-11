"""
Brochure Generator Module

Handles the AI-powered generation of company brochures using OpenAI's GPT models.
"""

import os
import json
from typing import Dict, Optional
from openai import OpenAI
from .scraper import WebsiteScraper
from .config import (
    DEFAULT_MODEL,
    MAX_CONTENT_LENGTH,
    FILE_ENCODING,
    LINK_SYSTEM_PROMPT,
    BROCHURE_SYSTEM_PROMPT,
    get_api_key,
    validate_api_key
)


class BrochureGenerator:
    """Main class for generating company brochures."""

    def __init__(self, api_key: Optional[str] = None, model: str = DEFAULT_MODEL):
        """
        Initialize the brochure generator.

        Args:
            api_key: OpenAI API key (optional if set in environment)
            model: OpenAI model to use for generation
        """
        self.api_key = api_key or get_api_key()
        if not validate_api_key(self.api_key):
            raise ValueError("Invalid OpenAI API key format.")

        self.model = model
        self.client = OpenAI(api_key=self.api_key)

    def get_relevant_links(self, website: WebsiteScraper) -> Dict:
        """
        Get relevant links from a website for brochure generation.

        Args:
            website: WebsiteScraper instance

        Returns:
            Dictionary containing relevant links
        """
        user_prompt = f"""Here is the list of links on the website of {website.url} -
please decide which of these are relevant web links for a brochure about the company, respond with the full https URL in JSON format.
Do not include Terms of Service, Privacy, email links.
Links (some might be relative links):
{chr(10).join(website.links)}"""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": LINK_SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt}
                ],
                response_format={"type": "json_object"}
            )
            return json.loads(response.choices[0].message.content)
        except Exception as e:
            print(f"Warning: Failed to get relevant links: {e}")
            return {"links": []}

    def get_all_details(self, url: str) -> str:
        """
        Get content from landing page and relevant sub-pages.

        Args:
            url: The main website URL

        Returns:
            Combined content from all relevant pages
        """
        result = "Landing page:\n"
        website = WebsiteScraper(url)
        result += website.get_contents()

        links = self.get_relevant_links(website)
        print(f"Found {len(links.get('links', []))} relevant links")

        for link in links.get("links", []):
            try:
                result += f"\n\n{link['type']}\n"
                sub_website = WebsiteScraper(link["url"])
                result += sub_website.get_contents()
            except Exception as e:
                print(f"Warning: Failed to scrape {link['url']}: {e}")

        return result[:MAX_CONTENT_LENGTH]  # Truncate if more than max characters

    def create_brochure(self, company_name: str, url: str, output_file: Optional[str] = None) -> str:
        """
        Create a brochure for the given company.

        Args:
            company_name: Name of the company
            url: Company website URL
            output_file: Optional file path to save the brochure

        Returns:
            Generated brochure content
        """
        user_prompt = f"""You are looking at a company called: {company_name}
Here are the contents of its landing page and other relevant pages; use this information to build a short brochure of the company in markdown.
{self.get_all_details(url)}"""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": BROCHURE_SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt}
                ]
            )
            result = response.choices[0].message.content

            if output_file:
                with open(output_file, 'w', encoding=FILE_ENCODING) as f:
                    f.write(result)
                print(f"Brochure saved to: {output_file}")

            return result
        except Exception as e:
            raise Exception(f"Failed to generate brochure: {e}")

    def stream_brochure(self, company_name: str, url: str, output_file: Optional[str] = None) -> str:
        """
        Create a brochure with streaming output.

        Args:
            company_name: Name of the company
            url: Company website URL
            output_file: Optional file path to save the brochure

        Returns:
            Generated brochure content
        """
        user_prompt = f"""You are looking at a company called: {company_name}
Here are the contents of its landing page and other relevant pages; use this information to build a short brochure of the company in markdown.
{self.get_all_details(url)}"""

        try:
            stream = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": BROCHURE_SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt}
                ],
                stream=True
            )

            response = ""
            print("Generating brochure...")
            for chunk in stream:
                if chunk.choices[0].delta.content:
                    content = chunk.choices[0].delta.content
                    response += content
                    print(content, end='', flush=True)

            print("\n\nBrochure generation complete!")

            if output_file:
                with open(output_file, 'w', encoding=FILE_ENCODING) as f:
                    f.write(response)
                print(f"Brochure saved to: {output_file}")

            return response
        except Exception as e:
            raise Exception(f"Failed to generate brochure: {e}")