import logging
from urllib.parse import urlencode

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.expected_conditions import visibility_of_element_located

from quackscrape.pages.page import Page
from quackscrape.utils import Driver, jiggle

_SEARCH_URL = "https://html.duckduckgo.com/html/"

logger = logging.getLogger(__name__)


class SearchPage(Page):
    def __init__(self, driver: Driver, url: str = _SEARCH_URL, timeout: int = 10):
        super().__init__(driver=driver, url=url, timeout=timeout)

    def next_page(self):
        self.click_on_element(by=By.XPATH, locator="//input[@value='Next']")

    def title_text(self) -> str:
        return self.element_text(By.CSS_SELECTOR, "h2.result__title > a")

    def get_search_results(self) -> list[WebElement]:
        return self.get_all_elements(By.CSS_SELECTOR, "div.web-result")

    def scrape_results_page(self) -> list[dict[str, str]]:
        element_list = self.driver.find_elements(By.CSS_SELECTOR, "div.web-result")
        results = []
        for element in element_list:
            url = element.find_element(
                By.CSS_SELECTOR, "h2.result__title > a"
            ).get_attribute("href")
            title = element.find_element(By.CSS_SELECTOR, "h2.result__title > a").text
            body = element.find_element(
                By.CSS_SELECTOR, "div.result__body > a.result__snippet"
            ).text
            record = {
                "url": url,
                "title": title,
                "body": body,
            }
            results.append(record)
            logger.info(f"Appended: {record} results.")
        return results

    def search(self, query_string: str, pages: int = 1) -> list[dict[str, str]]:
        if pages < 1:
            raise ValueError(f"Expected at least 1 page, got {pages} instead.")
        query_url = f"{self._url}?{urlencode({'q': query_string})}"
        logger.info(f"Query: {query_string}")
        results = []
        self.open(query_url)
        self.wait.until(visibility_of_element_located((By.ID, "links")))
        self.driver.implicitly_wait(jiggle(3))

        for i in range(pages):
            if i > 0:
                self.click_on_element(By.XPATH, "//input[@value='Next']")
            self.driver.execute_script(
                "window.scrollTo(0, document.body.scrollHeight);"
            )
            logger.info(f"Page {i + 1}")
            self.driver.implicitly_wait(jiggle(5))
            search_results = self.scrape_results_page()
            logger.info(f"Found: {len(search_results)} results.")
            results.extend(search_results)

        return results
