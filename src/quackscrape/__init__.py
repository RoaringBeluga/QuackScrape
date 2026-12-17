from pprint import pprint

from quackscrape.page_scraper import PageScraper
from quackscrape.search_scraper import SearchScraper
from quackscrape.utils import Driver, search_parameters

__all__ = [
    "Driver",
    "PageScraper",
    "SearchScraper",
]


def main() -> None:
    config = search_parameters()
    # scraper = SearchScraper(Driver(browser="firefox", remote_url="http://localhost"))
    driver = Driver(
        session_name=config.session_name,
        browser=config.browser,
        remote_url=config.remote_url,
        remote_port=config.remote_port,
        timeout=config.wait_timeout,
    )
    scraper = SearchScraper(driver=driver, timeout=config.wait_timeout)
    scraper.search(terms=config.search_term, pages=config.pages)
    results = scraper.last_results

    for idx, value in enumerate(results):
        print(f"-----=====##### *Record {idx + 1} started* #####=====-----")
        print(f"Title: {value['title']}")
        print(f"URL: {value['url']}")
        print(f"Body: {value['body']}")
        print(f"-----=====##### *Record {idx + 1} ended* #####=====-----\n\n")

    scraper = PageScraper(driver=driver, page_list=results, timeout=config.wait_timeout)
    scraper.fetch_pages()
    pages = scraper.results
    for idx, value in enumerate(pages):
        print(f"-----=====##### *Record {idx + 1} started* #####=====-----")
        pprint(value)
