#!/usr/bin/env python3
"""
Setup script for Company Brochure Generator
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="company-brochure-generator",
    version="1.0.0",
    author="Manoj Mishra",
    author_email="manojmishra.deb@gmail.com",
    description="A tool that generates professional company brochures from website content using OpenAI's GPT models",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/deXterbed/company-brochure-generator",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Marketing",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Internet :: WWW/HTTP :: Dynamic Content",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Text Processing :: Markup :: HTML",
    ],
    python_requires=">=3.7",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "company-brochure=company_brochure.cli:main",
        ],
    },
    keywords="ai, openai, brochure, website, scraping, marketing",
    project_urls={
        "Bug Reports": "https://github.com/deXterbed/company-brochure-generator/issues",
        "Source": "https://github.com/deXterbed/company-brochure-generator",
    },
)