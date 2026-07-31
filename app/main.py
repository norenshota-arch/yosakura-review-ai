from browser import BrowserManager
from review_reader import get_reviews
from reply_service import reply_review
from database import is_replied, save_reply
from config import AUTO_REPLY_STAR
from logger import logger
from safety import is_danger_review


def run():

    logger.info("システム起動")

    with BrowserManager() as page:

        reviews = get_reviews(page)

        logger.info(f"{len(reviews)}件取得")
        print(f"{len(reviews)}件取得")

        for review in reviews:

            if is_replied(review["review_id"]):
                logger.info(f"スキップ: {review['name']}")
                print("スキップ:", review["name"])
                continue

            if review["stars"] < AUTO_REPLY_STAR:
                logger.info(f"低評価スキップ: {review['name']}")
                print("低評価:", review["name"])
                continue

            if is_danger_review(review):
                logger.warning(f"危険レビュー: {review['name']}")
                print("危険レビュー:", review["name"])
                continue

            logger.info(f"返信対象: {review['name']}")

            reply_review(page, review)

            save_reply(review["review_id"])

            logger.info(
                f"返信完了 | {review['name']} | ★{review['stars']}"
            )

            print("保存完了")


if __name__ == "__main__":
    run()