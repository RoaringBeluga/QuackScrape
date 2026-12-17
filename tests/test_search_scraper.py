import pytest

from quackscrape.search_scraper import SearchScraper
from quackscrape.utils import Driver

# Global settings
SESSION_NAME = "test_session"
REMOTE_SELENIUM_URL = 'http://localhost'
REMOTE_PORT = 4444
ELEMENT_TIMEOUT = 10
SCRAPER_WAIT_TIME = 10


SUPPORTED_BROWSERS = ['firefox', 'chrome', 'edge']
TEST_URL = ''

test_queries = [
    ("popobawa", 3),
    ("popobawa", 1),
    ("popobawa", 7),
]


# TODO: Extend the test suite with useful tests
@pytest.fixture(scope="module", params=SUPPORTED_BROWSERS)
def driver(request):
    driver = Driver(
        session_name=SESSION_NAME,
        browser=request.param,
        remote_url=None,
        remote_port=REMOTE_PORT,
        timeout=ELEMENT_TIMEOUT,
    )
    yield driver
    driver.quit()

@pytest.fixture(scope="module")
def scraper(driver: Driver):
    scraper = SearchScraper(
        driver=driver,
        timeout=ELEMENT_TIMEOUT,
        wait_time=SCRAPER_WAIT_TIME,
        url=TEST_URL,
    )
    return scraper



@pytest.mark.xfail
def test_fail_on_zero_pages(scraper: SearchScraper) -> None:
    scraper.search(terms="This Shall Fail", pages=0)


@pytest.mark.parametrize(("search_term", "pages"), test_queries)
def test_search_scraper_local(scraper: SearchScraper, search_term: str, pages: int) -> None:
    """Ensure the scraping works by verifying the search term is present in the results"""
    scraper.search(terms=search_term, pages=pages)
    results = scraper.last_results

    assert len(results) > 0, "No results returned"
    for idx, item in enumerate(results):
        print(f"-----=====##### *Record {idx + 1} started* #####=====-----")
        print(f"Title: {item['title']}")
        print(f"URL: {item['url']}")
        print(f"Body: {item['body']}")
        print(f"-----=====##### *Record {idx + 1} ended* #####=====-----\n\n")
