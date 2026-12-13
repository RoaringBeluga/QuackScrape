from pprint import pprint

import pytest

from quackscrape.page_scraper import PageScraper
from quackscrape.search_scraper import SearchScraper
from quackscrape.utils import Driver, search_parameters


test_data = [
    ('chrome', 'popobawa', 3),
    ('firefox', 'popobawa', 3),
    ('edge', 'popobawa', 3),
    ('chrome', 'popobawa', 1),
    ('chrome', 'popobawa', 1),
    ('chrome', 'popobawa', 1),
]

# TODO: Extend the test suite with useful tests
@pytest.mark.parametrize("browser,search_term,pages", test_data)
def test_search_scraper_local(browser: str, search_term:str, pages:int) -> None:
    """Ensure the scraping works by verifying the search term is present in the results"""
    session_name = 'test_session'
    remote_port = 4444
    element_timeout = 20
    wait_timeout = 20
    url = 'https://html.duckduckgo.com/html/'

    driver = Driver(session_name=session_name, browser=browser, remote_url=None, remote_port=remote_port, timeout=element_timeout)
    scraper = SearchScraper(driver=driver, timeout=element_timeout, wait_timeout=wait_timeout, url=url)
    scraper.search(terms=search_term, pages=pages)
    results = scraper.last_results
    driver.quit()

    for idx, item in enumerate(results):
        print(f"-----=====##### *Record {idx + 1} started* #####=====-----")
        print(f'Title: {item["title"]}')
        print(f'URL: {item["url"]}')
        print(f'Body: {item["body"]}')
        print(f"-----=====##### *Record {idx + 1} ended* #####=====-----\n\n")
        assert (item['body'] + '\n ' + item['title']).lower().count(search_term.lower()) > 0

    # scraper = PageScraper(driver=driver, page_list=results, timeout=wait_timeout)
    # scraper.fetch_pages()
    # pages = scraper.results
    # for idx, value in enumerate(pages):
    #     print(f"-----=====##### *Record {idx + 1} started* #####=====-----")
    #     pprint(value)