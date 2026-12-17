import logging

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver as RemoteWebDriver
from selenium.webdriver.support.wait import WebDriverWait

from .utils import Driver

logger = logging.getLogger(__name__)


class PageScraper:
    def __init__(
        self, driver: Driver, page_list: list[dict[str, str]], timeout: int = 10
    ) -> None:
        self._driver: Driver = driver
        self._wait: WebDriverWait | None = None
        self._timeout = timeout
        self._page_list: list[dict[str, str]] = page_list
        self._results = []

    @property
    def driver(self) -> RemoteWebDriver:
        return self._driver.driver

    @property
    def wait(self) -> WebDriverWait:
        if self._wait is None:
            self._wait = self._driver.wait
        return self._wait

    @property
    def results(self) -> list[dict[str, str]]:
        return self._results

    def _fetch_page(self, url: str) -> str:
        self.driver.get(url)
        page_text = self.driver.find_element(By.TAG_NAME, "body").text
        return page_text

    def scrape_page(self, url: str) -> str:
        self.driver.get(url)
        page_text = self.driver.find_element(By.TAG_NAME, "body").text
        return page_text

    def fetch_pages(self) -> None:
        for item in self._page_list:
            page_text = self._fetch_page(item["url"])
            self._results.append(page_text)
