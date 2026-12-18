# QuackScrape

DuckDuckGo search result scraper utilizing Selenium.

## Features

- **Search DuckDuckGo**: Perform searches on DuckDuckGo using Selenium to navigate and extract results.
- **Content Extraction**: Scrape the text content from the pages listed in the search results.
- **Browser Support**: Supports Chrome, Firefox, and Edge.
- **Remote Selenium Support**: Connect to a remote Selenium server (e.g., Selenium Grid).
- **CLI Interface**: Easy to use from the command line with various configuration options.

## Installation

You can install `quackscrape` using `pip` or `uv`.

### Using `uv` (Recommended)

```bash
uv pip install .
```
or if installing from the package registry:
```shell
uv add quackscrape
```

### Using `pip`

```bash
pip install .
```

## Usage

### Command Line Interface

Once installed, you can use the `quackscrape` command.

#### Basic Search

To perform a demo search for "Chicken soup":

```bash
quackscrape
```

#### Custom Search Term and Pages

To search for "Python programming" and scrape the first 5 pages of results:

```bash
quackscrape --search-term "Python programming" --num-pages 5
```

#### Specifying Browser

To use Firefox instead of the default Chrome:

```bash
quackscrape --browser firefox
```

#### Using a Remote Selenium Server

To connect to a remote Selenium server:

```bash
quackscrape --remote-host http://your-selenium-server:4444
```

#### Available Command Line Options

| Option | Short | Default | Description |
|---|---|---|---|
| `--session-name` | `-S` | `scraper` | Session name for the driver |
| `--browser` | `-b` | `chrome` | Browser to use (`chrome`, `firefox`, `edge`) |
| `--remote-host` | `-U` | `None` | Remote host to connect to the remote Selenium server |
| `--remote-port` | `-P` | `4444` | Remote port |
| `--search-term` | `-s` | `Chicken soup` | Search term |
| `--wait-timeout` | `-W` | `20` | Timeout for waiting for UI elements (seconds) |
| `--wait-after` | `-w` | `30` | Wait time after the run completion (seconds) |
| `--num-pages` | `-p` | `3` | Number of pages to scrape |

### Python API

You can also use `quackscrape` as a library in your Python projects.

```python
from quackscrape import Driver, SearchScraper, PageScraper

# 1. Initialize the Driver
driver = Driver(browser="firefox", timeout=20)

# 2. Perform a search
scraper = SearchScraper(driver=driver, timeout=20)
scraper.search(terms="DuckDuckGo", pages=1)
results = scraper.last_results

# 3. Scrape content from the search result pages
page_scraper = PageScraper(driver=driver, page_list=results, timeout=20)
page_scraper.fetch_pages()
pages_content = page_scraper.results

for idx, content in enumerate(pages_content):
    print(f"Page {idx + 1} content:\n{content[:500]}...")

# 4. Clean up
driver.quit()
```

## Caveats
Chrome (Chromium, actually) does not work at the moment for some reason - may be due to some quirk in my local setup. Instead, the request returns `403 Forbidden`. The same error happens when trying to search via the HTML-only DuckDuckGo page as a normal user so it possibly is the quirk of local setup.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

(Specify your license here, e.g., MIT)
