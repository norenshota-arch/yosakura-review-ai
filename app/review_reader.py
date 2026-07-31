import re


def parse_star_time(text):

    stars = text.count("\ue838")

    if stars == 0:
        stars = text.count("★")

    review_time = re.sub(r"^[\ue838★]+\s*", "", text)

    return stars, review_time


def get_reviews(page):

    cards = page.locator(".OUCuxb")

    reviews = []

    for i in range(cards.count()):

        card = cards.nth(i)

        # 「その他」を押して全文表示
        more = card.get_by_text("その他")

        if more.count() > 0:
            try:
                more.click(timeout=500)
                page.wait_for_timeout(300)
            except:
                pass

        review_id = (
            card
            .locator("[data-review-id]")
            .first
            .get_attribute("data-review-id")
        )

        lines = card.inner_text().split("\n")

        stars, review_time = parse_star_time(lines[1])

        reviews.append({
            "review_id": review_id,
            "name": lines[0],
            "stars": stars,
            "time": review_time,
            "text": lines[2]
        })

    return reviews