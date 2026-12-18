# AI Agent Guide (AGENTS.md)

## 🏗️ Core Architecture
Respect these boundaries to ensure correct Selenium management and scraping flow:

1. **`Driver` (`quackscrape.utils.driver`)**: **Always** use this to obtain a WebDriver instance. Do not instantiate `webdriver.Chrome()` or similar directly.
2. **`SearchScraper` (`quackscrape.search_scraper`)**: Orchestrates DuckDuckGo searches. Relies on `SearchPage` for DOM interaction.
3. **`PageScraper` (`quackscrape.page_scraper`)**: Orchestrates content extraction from URLs produced by `SearchScraper`.

## 🛠️ Development Toolchain
- **Environment**: `uv` (Python 3.13+)
- **Commands**:
  - Install: `uv pip install .`
  - Test: `uv run pytest` (Generates reports in `report/`)
  - Lint: `uv run ruff check .`
  - Format: `uv run ruff format .`
  - Typecheck: `uv run ty`

## ⚠️ Gotchas & Constraints
- **Browser Issue**: Chrome/Chromium often returns `403 Forbidden`. Use `firefox` or `edge` for reliable testing/scraping.
- **Strictness**: `pytest` uses strict markers and config. `ruff` is configured for Python 3.13.
- **Reporting**: Test coverage and JUnit XML are automatically generated in the `report/` directory.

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
