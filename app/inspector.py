from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.connect_over_cdp("http://127.0.0.1:9222")
    context = browser.contexts[0]

    page = None
    for pg in context.pages:
        if "business.google.com" in pg.url:
            page = pg
            break

    if page is None:
        raise Exception("Business Profileが見つかりません")

    page.bring_to_front()

    print(page.title())
    print(page.url)

    page.pause()