#!/usr/bin/env python3
"""
Example usage of the Company Brochure Generator

This script demonstrates how to use the BrochureGenerator class
programmatically in your own Python code.
"""

from company_brochure import BrochureGenerator
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

def main():
    # Example 1: Basic usage
    print("=== Example 1: Basic Brochure Generation ===")
    try:
        generator = BrochureGenerator()
        brochure = generator.create_brochure(
            company_name="Anthropic",
            url="https://www.anthropic.com/"
        )
        print("Generated brochure:")
        print(brochure)
    except Exception as e:
        print(f"Error: {e}")

    print("\n" + "="*50 + "\n")

    # Example 2: Save to file
    print("=== Example 2: Save to File ===")
    try:
        generator = BrochureGenerator()
        brochure = generator.create_brochure(
            company_name="OpenAI",
            url="https://openai.com/",
            output_file="openai_brochure.md"
        )
        print("Brochure saved to openai_brochure.md")
    except Exception as e:
        print(f"Error: {e}")

    print("\n" + "="*50 + "\n")

    # Example 3: Streaming output
    print("=== Example 3: Streaming Output ===")
    try:
        generator = BrochureGenerator()
        brochure = generator.stream_brochure(
            company_name="Google",
            url="https://google.com/",
            output_file="google_brochure.md"
        )
        print("\nStreaming complete!")
    except Exception as e:
        print(f"Error: {e}")

    print("\n" + "="*50 + "\n")

    # Example 4: Custom model
    print("=== Example 4: Using Different Model ===")
    try:
        generator = BrochureGenerator(model="gpt-4o")
        brochure = generator.create_brochure(
            company_name="Microsoft",
            url="https://microsoft.com/",
            output_file="microsoft_brochure.md"
        )
        print("Brochure generated with GPT-4o model")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()