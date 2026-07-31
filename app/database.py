import sqlite3

conn = sqlite3.connect("reviews.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS replied_reviews(
    review_id TEXT PRIMARY KEY,
    replied_at TEXT
)
""")

conn.commit()


def is_replied(review_id):

    cur.execute(
        "SELECT 1 FROM replied_reviews WHERE review_id=?",
        (review_id,)
    )

    return cur.fetchone() is not None


def save_reply(review_id):

    cur.execute(
        """
        INSERT INTO replied_reviews
        VALUES (?,datetime('now'))
        """,
        (review_id,)
    )

    conn.commit()