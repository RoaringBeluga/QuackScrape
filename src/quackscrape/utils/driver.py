import logging

from selenium import webdriver
from selenium.webdriver.remote.webdriver import WebDriver as RemoteWebDriver
from selenium.webdriver.support.wait import WebDriverWait

logger = logging.getLogger(__name__)


class Driver:
    def __init__(
        self,
        timeout: int = 10,
        browser: str = "chrome",
        remote_url: str | None = None,
        remote_port: int = 4444,
        subpath: str = '',
        session_name: str = "scraper",
    ) -> None:
        self._driver = None
        self._wait = None
        self._timeout = timeout
        self._browser = browser
        self._session_name = session_name
        self._remote_url = remote_url
        self._remote_port = remote_port
        self._sub_path = subpath
        self._initiator = (
            self._setup_remote_driver
            if remote_url is not None
            else (
                self._setup_chrome_driver
                if browser == "chrome"
                else self._setup_firefox_driver
                if browser == "firefox"
                else self._setup_edge_driver
            )
        )

    @property
    def driver(self) -> RemoteWebDriver:
        if self._driver is None:
            self._initiator()
        return self._driver

    @property
    def wait(self) -> WebDriverWait:
        if self._wait is None:
            self._wait = WebDriverWait(self.driver, self._timeout)
        return self._wait

    def _setup_chrome_driver(self) -> None:
        try:
            self._driver = webdriver.Chrome()
            self._wait = WebDriverWait(self._driver, self._timeout)
            logger.info("Set up Chrome driver successfully.")
        except Exception:
            logger.error("Failed to setup Chrome driver")
            raise

    def _setup_firefox_driver(self):
        try:
            self._driver = webdriver.Firefox()
            self._wait = WebDriverWait(self._driver, self._timeout)
            logger.info("Set up Chrome driver successfully.")
        except Exception:
            logger.error("Failed to setup Chrome driver")
            raise

    def _setup_edge_driver(self):
        try:
            self._driver = webdriver.Edge()
            self._wait = WebDriverWait(self._driver, self._timeout)
            logger.info("Set up Chrome driver successfully.")
        except Exception:
            logger.error("Failed to setup Chrome driver")
            raise

    def _setup_remote_driver(self) -> None:
        options = (
            webdriver.ChromeOptions()
            if self._browser == "chrome"
            else webdriver.FirefoxOptions()
            if self._browser == "firefox"
            else webdriver.EdgeOptions()
        )
        options.set_capability("se:recordVideo", True)
        options.set_capability("se:screenResolution", "1920x1080")
        options.set_capability("se:name", self._session_name)
        try:
            self._driver = webdriver.Remote(
                options=options,
                command_executor=f"{self._remote_url}:{self._remote_port}{self._sub_path}",
            )
            self._wait = WebDriverWait(self._driver, self._timeout)
            logger.info("Set up remote driver successfully.")
            logger.info(f"{self._remote_url}:{self._remote_port}{self._sub_path}")
        except Exception:
            logger.error("Failed to setup remote driver")
            raise

    def quit(self):
        self._driver.quit()
