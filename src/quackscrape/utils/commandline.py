import argparse


class Config:
    def __init__(self):
        self.session_name: str = "scraper"
        self.browser: str = "chrome"
        self.remote_url = None
        self.remote_port: int = 4444
        self.search_term: str = "Chicken soup"
        self.wait_timeout: int = 20
        self.wait_after_run: int = 30
        self.pages: int = 1


def port_type(port: int) -> int:
    if port in range(65536):
        return port
    else:
        raise ValueError(f"Port number {port} out of range [0, 65535]")


def search_parameters() -> Config:
    """Search result scraper"""
    search_parser = argparse.ArgumentParser()
    search_parser.add_argument(
        "-S", "--session-name", type=str, default="scraper", help="Session name"
    )
    search_parser.add_argument(
        "-b",
        "--browser",
        choices=["chrome", "firefox", "edge"],
        default="chrome",
        help="Browser to use",
    )
    search_parser.add_argument(
        "-U",
        "--remote-host",
        type=str,
        default=None,
        help="Remote host - set to connect ot the remote Selenium server",
    )
    search_parser.add_argument(
        "-P", "--remote-port", type=port_type, default=4444, help="Remote port"
    )
    search_parser.add_argument(
        "-s", "--search-term", type=str, default="Chicken soup", help="Search term"
    )
    search_parser.add_argument(
        "-W",
        "--wait-timeout",
        type=int,
        default=20,
        help="Timeout for waiting for UI elements",
    )
    search_parser.add_argument(
        "-w",
        "--wait-after",
        type=int,
        default=30,
        help="Wait time after the run completion",
    )
    search_parser.add_argument(
        "-p", "--num-pages", type=int, default=3, help="Number of pages to scrape"
    )

    config = Config()
    args = search_parser.parse_args()
    config.session_name = args.session_name
    config.browser = args.browser
    config.remote_url = args.remote_host
    config.remote_port = args.remote_port
    config.search_term = args.search_term
    config.wait_timeout = args.wait_timeout
    config.wait_after_run = args.wait_after
    config.pages = args.num_pages

    return config


def page_parameters() -> Config:
    """Search result scraper"""
    search_parser = argparse.ArgumentParser()
    search_parser.add_argument(
        "-S", "--session-name", type=str, default="scraper", help="Session name"
    )
    search_parser.add_argument(
        "-b",
        "--browser",
        choices=["chrome", "firefox", "edge"],
        default="chrome",
        help="Browser to use",
    )
    search_parser.add_argument(
        "-U",
        "--remote-host",
        type=str,
        default=None,
        help="Remote host - set to connect ot the remote Selenium server",
    )
    search_parser.add_argument(
        "-P", "--remote-port", type=port_type, default=4444, help="Remote port"
    )
    search_parser.add_argument(
        "-s", "--search-term", type=str, default="Chicken soup", help="Search term"
    )
    search_parser.add_argument(
        "-W",
        "--wait-timeout",
        type=int,
        default=20,
        help="Timeout for waiting for UI elements",
    )
    search_parser.add_argument(
        "-w",
        "--wait-after",
        type=int,
        default=30,
        help="Wait time after the run completion",
    )
    search_parser.add_argument(
        "-p", "--num-pages", type=int, default=3, help="Number of pages to scrape"
    )

    config = Config()
    args = search_parser.parse_args()
    config.session_name = args.session_name
    config.browser = args.browser
    config.remote_url = args.remote_host
    config.remote_port = args.remote_port
    config.search_term = args.search_term
    config.wait_timeout = args.wait_timeout
    config.wait_after_run = args.wait_after
    config.pages = args.num_pages
