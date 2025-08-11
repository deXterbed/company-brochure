"""
Command Line Interface Module

Handles the command-line interface for the Company Brochure Generator.
"""

import sys
import argparse
from dotenv import load_dotenv
from .generator import BrochureGenerator
from .config import DEFAULT_MODEL, SUPPORTED_MODELS

# Load environment variables
load_dotenv()


def create_parser() -> argparse.ArgumentParser:
    """
    Create and configure the argument parser.

    Returns:
        Configured ArgumentParser instance
    """
    parser = argparse.ArgumentParser(
        description="Generate professional company brochures from website content",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=f"""
Examples:
  python -m company_brochure "Anthropic" "https://www.anthropic.com/"
  python -m company_brochure "OpenAI" "https://openai.com/" --output brochure.md
  python -m company_brochure "Google" "https://google.com/" --stream --model gpt-4

Supported models: {', '.join(SUPPORTED_MODELS)}
        """
    )

    parser.add_argument("company_name", help="Name of the company")
    parser.add_argument("url", help="Company website URL")
    parser.add_argument("--output", "-o", help="Output file path (optional)")
    parser.add_argument("--stream", "-s", action="store_true", help="Stream the output in real-time")
    parser.add_argument("--model", "-m", default=DEFAULT_MODEL,
                       choices=SUPPORTED_MODELS,
                       help=f"OpenAI model to use (default: {DEFAULT_MODEL})")
    parser.add_argument("--api-key", help="OpenAI API key (optional, can use OPENAI_API_KEY env var)")

    return parser


def validate_args(args: argparse.Namespace) -> None:
    """
    Validate command line arguments.

    Args:
        args: Parsed command line arguments

    Raises:
        ValueError: If arguments are invalid
    """
    if not args.company_name or not args.url:
        raise ValueError("Company name and URL are required")

    if not args.url.startswith(('http://', 'https://')):
        raise ValueError("URL must start with http:// or https://")

    if args.model not in SUPPORTED_MODELS:
        raise ValueError(f"Unsupported model: {args.model}. Supported models: {', '.join(SUPPORTED_MODELS)}")


def main():
    """Main CLI function."""
    parser = create_parser()
    args = parser.parse_args()

    try:
        # Validate arguments
        validate_args(args)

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