#!/usr/bin/env python3
"""
Resume PDF Generator

This script generates a professional PDF resume from YAML data and an HTML template.
It uses Playwright to render the HTML and convert it to PDF.

Usage:
    python generate_resume.py [--output OUTPUT_FILE] [--data DATA_FILE] [--template TEMPLATE_FILE]

Examples:
    python generate_resume.py                                    # Uses defaults
    python generate_resume.py --output my_resume.pdf             # Custom output
    python generate_resume.py --data resume.yaml --output out.pdf
"""

import argparse
import sys
from pathlib import Path
from typing import Optional

import yaml
from jinja2 import Environment, FileSystemLoader, Template


def load_resume_data(data_file: str) -> dict:
    """Load resume data from YAML file."""
    try:
        with open(data_file, "r") as f:
            data = yaml.safe_load(f)
        if not data:
            raise ValueError(f"No data found in {data_file}")
        return data
    except FileNotFoundError:
        print(f"Error: Resume data file '{data_file}' not found.")
        sys.exit(1)
    except yaml.YAMLError as e:
        print(f"Error parsing YAML file '{data_file}': {e}")
        sys.exit(1)


def load_template(template_file: str) -> str:
    """Load HTML template from file."""
    try:
        with open(template_file, "r") as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: Template file '{template_file}' not found.")
        sys.exit(1)


def render_html(template: str, data: dict) -> str:
    """Render HTML from template and data."""
    try:
        jinja_template = Template(template)
        return jinja_template.render(**data)
    except Exception as e:
        print(f"Error rendering template: {e}")
        sys.exit(1)


def generate_pdf(
    html_content: str,
    output_file: str,
    format: str = "Letter",
    margin: str = "0.5in",
) -> None:
    """Generate PDF from HTML content using Playwright."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print(
            "Error: Playwright is not installed."
            "\nInstall it with: pip install playwright"
            "\nThen run: playwright install"
        )
        sys.exit(1)

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()

            # Set content and wait for rendering
            page.set_content(html_content)

            # Generate PDF with margins
            page.pdf(
                path=output_file,
                format=format,
                margin={
                    "top": margin,
                    "right": margin,
                    "bottom": margin,
                    "left": margin,
                },
                print_background=True,
            )

            browser.close()

        print(f"✓ Resume generated successfully: {output_file}")
    except Exception as e:
        print(f"Error generating PDF: {e}")
        sys.exit(1)


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Generate a professional PDF resume from YAML data and HTML template.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python generate_resume.py                                    # Uses defaults
  python generate_resume.py --output my_resume.pdf             # Custom output
  python generate_resume.py --data resume.yaml --output out.pdf
        """,
    )

    parser.add_argument(
        "--data",
        default="resume.yaml",
        help="Path to YAML resume data file (default: resume.yaml)",
    )
    parser.add_argument(
        "--template",
        default="resume_template.html",
        help="Path to HTML template file (default: resume_template.html)",
    )
    parser.add_argument(
        "--output",
        default="resume.pdf",
        help="Output PDF file path (default: resume.pdf)",
    )
    parser.add_argument(
        "--format",
        default="Letter",
        choices=["Letter", "A4"],
        help="Paper format (default: Letter)",
    )
    parser.add_argument(
        "--margin",
        default="0.5in",
        help="Page margins (default: 0.5in)",
    )

    args = parser.parse_args()

    # Load and process
    print(f"Loading resume data from {args.data}...")
    data = load_resume_data(args.data)

    print(f"Loading template from {args.template}...")
    template = load_template(args.template)

    print("Rendering HTML...")
    html = render_html(template, data)

    print(f"Generating PDF ({args.format} format)...")
    generate_pdf(html, args.output, format=args.format, margin=args.margin)


if __name__ == "__main__":
    main()
