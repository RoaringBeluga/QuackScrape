import pytest

from quackscrape.search_scraper import SearchScraper
from quackscrape.utils import Driver

# Global settings
SESSION_NAME = "test_session"
REMOTE_SELENIUM_URL = 'http://localhost'
SELENIUM_GRID_SUB_PATH = ''
REMOTE_PORT = 4444
ELEMENT_TIMEOUT = 10
SCRAPER_WAIT_TIME = 10


SUPPORTED_BROWSERS = ['firefox', 'chrome', 'edge']
TEST_URL = 'http://html.duckduckgo.com/html/'

test_queries = [
    ("popobawa", 3),
    ("popobawa", 1),
    ("popobawa", 7),
]


# TODO: Extend the test suite with useful tests
# TODO: Add command-line configuration for tests
@pytest.fixture(scope="module", params=SUPPORTED_BROWSERS)
def local_driver(request):
    driver = Driver(
        session_name=SESSION_NAME,
        browser=request.param,
        remote_url=None,
        remote_port=REMOTE_PORT,
        timeout=ELEMENT_TIMEOUT,
    )
    yield driver
    driver.quit()

@pytest.fixture(scope="module", params=SUPPORTED_BROWSERS)
def remote_driver(request):
    """Get driver for Selenium Grid"""
    driver = Driver(
        session_name=SESSION_NAME,
        browser=request.param,
        remote_url=REMOTE_SELENIUM_URL,
        remote_port=REMOTE_PORT,
        subpath=SELENIUM_GRID_SUB_PATH,
        timeout=ELEMENT_TIMEOUT,
    )
    yield driver
    driver.quit()

@pytest.fixture(scope="module")
def local_scraper(local_driver: Driver):
    scraper = SearchScraper(
        driver=local_driver,
        timeout=ELEMENT_TIMEOUT,
        wait_time=SCRAPER_WAIT_TIME,
        url=TEST_URL,
    )
    return scraper


@pytest.fixture(scope="module")
def grid_scraper(remote_driver: Driver):
    """Run on Selenium Grid"""
    scraper = SearchScraper(
        driver=remote_driver,
        timeout=ELEMENT_TIMEOUT,
        wait_time=SCRAPER_WAIT_TIME,
        url=TEST_URL,
    )
    return scraper

def test_fail_on_zero_pages(local_scraper: SearchScraper) -> None:
    with pytest.raises(ValueError) as search_error:
        local_scraper.search(terms="This Shall Fail", pages=0)
    assert "Expected at least 1 page" in str(search_error.value)


@pytest.mark.parametrize(("search_term", "pages"), test_queries)
def test_search_scraper_local(local_scraper: SearchScraper, search_term: str, pages: int) -> None:
    """Ensure the scraping works by verifying the search results are not empty. Runs locally."""
    local_scraper.search(terms=search_term, pages=pages)
    results = local_scraper.last_results
    search_term_found = False

    assert len(results) > 0, "No results returned"
    for idx, item in enumerate(results):
        print(f"-----=====##### *Record {idx + 1} started* #####=====-----")
        print(f"Title: {item['title']}")
        print(f"URL: {item['url']}")
        print(f"Body: {item['body']}")
        print(f"-----=====##### *Record {idx + 1} ended* #####=====-----\n\n")
        if f"[{item['title']}] -> '{item['body']}'".lower().count(search_term) > 0:
            search_term_found = True
            break
    assert search_term_found, "No correct results returned"

@pytest.mark.parametrize(("search_term", "pages"), test_queries)
def test_search_scraper_grid(grid_scraper, search_term: str, pages: int) -> None:
    """Ensure the scraping works by verifying the search results are not empty. Runs on Selenium Grid."""
    grid_scraper.search(terms=search_term, pages=pages)
    results = grid_scraper.last_results
    search_term_found = False

    assert len(results) > 0, "No results returned"
    for idx, item in enumerate(results):
        print(f"-----=====##### *Record {idx + 1} started* #####=====-----")
        print(f"Title: {item['title']}")
        print(f"URL: {item['url']}")
        print(f"Body: {item['body']}")
        print(f"-----=====##### *Record {idx + 1} ended* #####=====-----\n\n")
        if f"[{item['title']}] -> '{item['body']}'".lower().count(search_term) > 0:
            search_term_found = True
            break
    assert search_term_found, "No correct results returned"
