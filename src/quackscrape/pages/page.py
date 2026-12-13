import logging
import time
from urllib.parse import urlencode

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.expected_conditions import visibility_of_element_located
from selenium.webdriver.support.relative_locator import RelativeBy
from selenium.webdriver.support.wait import WebDriverWait

from quackscrape.utils import Driver, jiggle


class Page:

    def __init__(self, driver: Driver, url: str, timeout: int = 10):
        self._driver: Driver = driver
        self._wait: WebDriverWait|None = None
        self._timeout = timeout
        self._url = url

    @property
    def driver(self) -> WebDriver:
        return self._driver.driver

    @property
    def wait(self) -> WebDriverWait:
        if self._wait is None:
            self._wait = self._driver.wait
        return self._driver.wait

    def open(self, url: str) -> None:
        self.driver.get(url)

    def click_on_element(self, by: str|By|RelativeBy, locator: str) -> None:
        self.driver.find_element(by, locator).click()

    def element_text(self, by: str|By|RelativeBy, locator: str) -> str:
        return self.driver.find_element(by, locator).text

    def get_all_elements(self, by: str|By|RelativeBy, locator: str) -> list[WebElement]:
        return self.driver.find_elements(by, locator)


