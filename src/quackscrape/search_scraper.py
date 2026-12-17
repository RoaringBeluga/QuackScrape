import logging
import time

from .pages.search_page import SearchPage
from .utils import Driver

_SEARCH_URL = "https://html.duckduckgo.com/html/"

logger = logging.getLogger(__name__)


class SearchScraper:
    def __init__(
        self,
        driver: Driver,
        timeout: int = 10,
        wait_timeout: int = 20,
        url: str = _SEARCH_URL,
    ):
        self._page = SearchPage(driver=driver, timeout=timeout)
        self._wait_timeout = wait_timeout
        self._results = []

    @property
    def results(self) -> list[list[dict[str, str]]]:
        return self._results

    @property
    def last_results(self) -> list[dict[str, str]]:
        return self._results[-1]

    def search(self, terms: list[str] | str, pages: int = 1) -> None:
        query_string = terms if isinstance(terms, str) else " ".join(terms)
        results = self._page.search(query_string=query_string, pages=pages)
        logger.info(f"{len(results)} results scraped!")
        time.sleep(self._wait_timeout)
        self._results.append(results)
