#!/usr/bin/env python3
"""
Company Brochure Generator

A tool that scrapes company websites and generates professional brochures
using OpenAI's GPT models.
"""

import os
import sys
import argparse
import requests
import json
from typing import List, Dict, Optional
from dotenv import load_dotenv
from bs4 import BeautifulSoup
from openai import OpenAI

# Load environment variables
load_dotenv(override=True)

class WebsiteScraper:
    """A utility class to scrape and parse website content."""

    def __init__(self, url: str):
        self.url = url
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36"
        }
        self._scrape_website()

    def _scrape_website(self):
        """Scrape the website and extract content."""
        try:
            response = requests.get(self.url, headers=self.headers, timeout=30)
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
            for irrelevant in soup.body(["script", "style", "img", "input"]):
                irrelevant.decompose()
            self.text = soup.body.get_text(separator="\n", strip=True)
        else:
            self.text = ""

        # Extract links
        links = [link.get('href') for link in soup.find_all('a')]
        self.links = [link for link in links if link]

    def get_contents(self) -> str:
        """Return formatted content."""
        return f"Webpage Title:\n{self.title}\nWebpage Contents:\n{self.text}\n\n"

class BrochureGenerator:
    """Main class for generating company brochures."""

    def __init__(self, api_key: Optional[str] = None, model: str = 'gpt-4o-mini'):
        self.api_key = api_key or os.getenv('OPENAI_API_KEY')
        if not self.api_key:
            raise ValueError("OpenAI API key is required. Set OPENAI_API_KEY environment variable or pass it as parameter.")

        if not (self.api_key.startswith('sk-') and len(self.api_key) > 10):
            raise ValueError("Invalid OpenAI API key format.")

        self.model = model
        self.client = OpenAI(api_key=self.api_key)

        # System prompts
        self.link_system_prompt = """You are provided with a list of links found on a webpage.
You are able to decide which of the links would be most relevant to include in a brochure about the company,
such as links to an About page, or a Company page, or Careers/Jobs pages.
You should respond in JSON as in this example:
{
    "links": [
        {"type": "about page", "url": "https://full.url/goes/here/about"},
        {"type": "careers page", "url": "https://another.full.url/careers"}
    ]
}"""

        self.brochure_system_prompt = """You are an assistant that analyzes the contents of several relevant pages from a company website
and creates a short brochure about the company for prospective customers, investors and recruits. Respond in markdown.
Include details of company culture, customers and careers/jobs if you have the information."""

    def get_relevant_links(self, website: WebsiteScraper) -> Dict:
        """Get relevant links from a website for brochure generation."""
        user_prompt = f"""Here is the list of links on the website of {website.url} -
please decide which of these are relevant web links for a brochure about the company, respond with the full https URL in JSON format.
Do not include Terms of Service, Privacy, email links.
Links (some might be relative links):
{chr(10).join(website.links)}"""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": self.link_system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                response_format={"type": "json_object"}
            )
            return json.loads(response.choices[0].message.content)
        except Exception as e:
            print(f"Warning: Failed to get relevant links: {e}")
            return {"links": []}

    def get_all_details(self, url: str) -> str:
        """Get content from landing page and relevant sub-pages."""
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

        return result[:5000]  # Truncate if more than 5,000 characters

    def create_brochure(self, company_name: str, url: str, output_file: Optional[str] = None) -> str:
        """Create a brochure for the given company."""
        user_prompt = f"""You are looking at a company called: {company_name}
Here are the contents of its landing page and other relevant pages; use this information to build a short brochure of the company in markdown.
{self.get_all_details(url)}"""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": self.brochure_system_prompt},
                    {"role": "user", "content": user_prompt}
                ]
            )
            result = response.choices[0].message.content

            if output_file:
                with open(output_file, 'w', encoding='utf-8') as f:
                    f.write(result)
                print(f"Brochure saved to: {output_file}")

            return result
        except Exception as e:
            raise Exception(f"Failed to generate brochure: {e}")

    def stream_brochure(self, company_name: str, url: str, output_file: Optional[str] = None) -> str:
        """Create a brochure with streaming output."""
        user_prompt = f"""You are looking at a company called: {company_name}
Here are the contents of its landing page and other relevant pages; use this information to build a short brochure of the company in markdown.
{self.get_all_details(url)}"""

        try:
            stream = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": self.brochure_system_prompt},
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
                with open(output_file, 'w', encoding='utf-8') as f:
                    f.write(response)
                print(f"Brochure saved to: {output_file}")

            return response
        except Exception as e:
            raise Exception(f"Failed to generate brochure: {e}")

def main():
    """Main CLI function."""
    parser = argparse.ArgumentParser(
        description="Generate professional company brochures from website content",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python run.py "Anthropic" "https://www.anthropic.com/"
  python run.py "OpenAI" "https://openai.com/" --output brochure.md
  python run.py "Google" "https://google.com/" --stream --model gpt-4
        """
    )

    parser.add_argument("company_name", help="Name of the company")
    parser.add_argument("url", help="Company website URL")
    parser.add_argument("--output", "-o", help="Output file path (optional)")
    parser.add_argument("--stream", "-s", action="store_true", help="Stream the output in real-time")
    parser.add_argument("--model", "-m", default="gpt-4o-mini", help="OpenAI model to use (default: gpt-4o-mini)")
    parser.add_argument("--api-key", help="OpenAI API key (optional, can use OPENAI_API_KEY env var)")

    args = parser.parse_args()

    try:
        # Initialize the brochure generator
        generator = BrochureGenerator(api_key=args.api_key, model=args.model)

        # Generate the brochure
        if args.stream:
            generator.stream_brochure(args.company_name, args.url, args.output)
        else:
            result = generator.create_brochure(args.company_name, args.url, args.output)
            if not args.output:
                print(result)

    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()