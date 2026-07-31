from browser import BrowserManager

with BrowserManager() as page:

    cards = page.locator(".OUCuxb")

    first = cards.nth(0)

    print(first.locator("[data-review-id]").count())

    if first.locator("[data-review-id]").count():
        print(
            first.locator("[data-review-id]").first.get_attribute("data-review-id")
        )