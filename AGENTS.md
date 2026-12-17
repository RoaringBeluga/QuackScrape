# AI Agent Guide (AGENTS.md)

This document is specifically designed to provide context and guidance to AI agents working in this repository. It aims to reduce exploration time and ensure consistency with the project's architecture and development standards.

## 🎯 Purpose Statement

The goal of this file is to provide a "mental model" of the `QuackScrape` project, allowing agents to understand the codebase, its core abstractions, and the expected development workflows immediately upon entering the session.

## 📝 Project Context

**QuackScrape** is a Python-based tool designed to automate DuckDuckGo searches and extract content from the resulting web pages. It utilizes **Selenium** to handle browser automation, allowing it to interact with web elements as a human would.

**Primary Workflow:**
1.  Perform a search on DuckDuckGo using `SearchScraper`.
2.  Extract a list of URLs from the search results.
3.  Navigate to each URL and scrape the text content using `PageScraper`.

## 🏗️ Core Architecture

The project is organized around three main abstractions. Agents should respect these boundaries:

### 1. `Driver` (`quackscrape.utils.driver`)
The foundational abstraction for Selenium WebDriver management.
- **Responsibility**: Handles browser initialization (Chrome, Firefox, Edge), remote Selenium connection, session naming, and timeout settings.
- **Agent Note**: **Always** use the `Driver` class to obtain a WebDriver instance. Do not instantiate `webdriver.Chrome()` or similar directly.

### 2. `SearchScraper` (`quackscrape.search_scraper`)
The orchestrator for the search phase.
- **Responsibility**: Navigates to DuckDuckGo, enters search terms, and parses the search results page to extract titles, URLs, and snippets.
- **Agent Note**: This class relies on `SearchPage` for the actual DOM interaction.

### 3. `PageScraper` (`quackscrape.page_scraper`)
The orchestrator for the extraction phase.
- **Responsibility**: Takes a list of result dictionaries and iterates through them, using the `Driver` to visit each URL and extract the page text.
- **Agent Note**: This class is designed to work with the results produced by `SearchScraper`.

## 🛠️ Development Toolchain

The project uses modern Python tooling. Agents should use the following commands:

- **Environment & Dependencies**: Managed via `uv`.
  - Install dependencies: `uv pip install .`
  - Run scripts: `uv run <command>`
- **Testing**: Managed via `pytest`.
  - Run all tests: `uv run pytest`
  - Run specific test: `uv run pytest tests/test_filename.py`
- **Linting & Formatting**: Managed via `ruff`.
  - Linting: `uv run ruff check .`
  - Formatting: `uv run ruff format .`

## 🤖 Agent Workflows & Best Practices

### 🆕 Adding New Features
- **Scraping Targets**: If adding support for a new search engine or site, follow the pattern: create a `Page` object for DOM interaction and a `Scraper` class to orchestrate it.
- **Consistency**: Use type hints (PEP 484), `logging` instead of `print`, and follow the existing `src` layout.

### ✅ Quality Standards
- **Testing**: Every modification or new feature **must** include corresponding tests in the `tests/` directory.
- **Type Safety**: Maintain strict type hinting.
- **Clean Code**: Ensure code is formatted with `ruff` before finalizing a task.

## 🗺️ Project Map

```text
.
├── pyproject.toml          # Project metadata and dependencies
├── README.md               # User documentation
├── src/
│   └── quackscrape/        # Main package
│       ├── __init__.py     # Package entry point & main()
│       ├── page_scraper.py # Content extraction logic
│       ├── search_scraper.py # Search orchestration logic
│       ├── pages/          # DOM interaction abstractions
│       │   ├── page.py
│       │   └── search_page.py
│       └── utils/          # Shared utilities (Driver, CLI)
│           ├── commandline.py
│           ├── driver.py
│           └── __init__.py
└── tests/                  # Test suite
```
