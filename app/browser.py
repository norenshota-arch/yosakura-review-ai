from playwright.sync_api import sync_playwright


class BrowserManager:

    def __enter__(self):
        self.playwright = sync_playwright().start()

        self.browser = self.playwright.chromium.connect_over_cdp(
            "http://127.0.0.1:9222"
        )

        self.context = self.browser.contexts[0]

        self.page = next(
            p for p in self.context.pages
            if "business.google.com" in p.url
        )

        return self.page

    def __exit__(self, exc_type, exc, tb):
        self.playwright.stop()