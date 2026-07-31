from ai_service import generate_reply
from config import AUTO_POST


def reply_review(page, review):

    review_root = page.locator(
        f'[data-review-id="{review["review_id"]}"]'
    )

    card = review_root.locator(
        "xpath=ancestor::*[contains(@class,'OUCuxb')]"
    ).first

    card.get_by_text("返信").click()

    page.locator("textarea").wait_for()

    reply = generate_reply(review)

    page.locator("textarea").fill(reply)

    print("=" * 60)
    print(review["name"])
    print(reply)

    if AUTO_POST:
        page.get_by_role(
            "button",
            name="返信を投稿"
        ).click()

        print("投稿しました")