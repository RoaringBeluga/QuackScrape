import logging
import time
from urllib.parse import urlencode

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.expected_conditions import visibility_of_element_located
from selenium.webdriver.support.wait import WebDriverWait

from .utils import Driver, jiggle

_SEARCH_URL = "https://html.duckduckgo.com/html/"

logger = logging.getLogger(__name__)

class SearchScraper:
    def __init__(self, driver: Driver, timeout: int = 10, wait_timeout: int = 20, url: str = _SEARCH_URL):
        self._driver: Driver = driver
        self._wait: WebDriverWait|None = None
        self._url = url
        self._timeout = timeout
        self._wait_timeout = wait_timeout
        self._results = []

    @property
    def driver(self) -> WebDriver:
        return self._driver.driver

    @property
    def wait(self) -> WebDriverWait:
        if self._wait is None:
            self._wait = self._driver.wait
        return self._driver.wait

    @property
    def results(self) -> list[list[dict[str, str]]]:
        return self._results

    @property
    def last_results(self) -> list[dict[str, str]]:
        return self._results[-1]

    def scrape_results_page(self) -> list[dict[str, str]]:
        element_list = self.driver.find_elements(By.CSS_SELECTOR, "div.web-result")
        results = []
        for element in element_list:
            url = element.find_element(By.CSS_SELECTOR, "h2.result__title > a").get_attribute('href')
            title = element.find_element(By.CSS_SELECTOR, "h2.result__title > a").text
            body = element.find_element(By.CSS_SELECTOR, "div.result__body > a.result__snippet").text
            results.append({
                "url": url,
                "title": title,
                "body": body,
            })
        return results


    def search(self, terms: list[str]|str, pages: int = 1) -> None:
        query_string = terms if isinstance(terms, str) else " ".join(terms)
        self.driver.get(f"{self._url}?{urlencode({"q": query_string})}")
        results = []
        self.wait.until(visibility_of_element_located((By.ID, "links")))
        self.driver.implicitly_wait(jiggle(3))
        print("I see it!")
        for i in range(pages):
            # button_next = self.driver.find_element(By.XPATH, "//input[@value='Next']")
            if i > 0:
                self.driver.find_element(By.XPATH, "//input[@value='Next']").click()
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            # ActionChains(self.driver).scroll_to_element(button_next).move_to_element(button_next).perform()
            print(f"Page {i+1}")
            self.driver.implicitly_wait(jiggle(5))
            search_results = self.scrape_results_page()
            print(f"Found: {len(search_results)} results.")
            results.extend(search_results)
        # pprint(results)
        self._results.append(results)
        print(len(results), " results scraped!")
        time.sleep(self._wait_timeout)