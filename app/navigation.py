from playwright.sync_api import Page


class Navigation:

    def __init__(self, page: Page):
        self.page = page

    def open_business_profile(self):

        print("Business Profileを開いています...")

        self.page.goto(
            "https://business.google.com/",
            wait_until="domcontentloaded",
            timeout=60000
        )

        self.page.wait_for_timeout(5000)

    def open_reviews(self):

        print("レビュー画面へ移動します...")

        self.page.get_by_role(
            "link",
            name="レビュー"
        ).click()

        self.page.wait_for_timeout(3000)