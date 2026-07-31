from app.ai_service import generate_reply
from app.rules import should_auto_reply
from app.database import init_db, save_review

review = "鰻がとても美味しかったです。また富士山に来たら行きます。"

stars = 5

print("自動返信:", should_auto_reply(stars, review))
print()

reply = generate_reply(review)

print(reply)

init_db()

save_review(
    review_id="sample001",
    stars=stars,
    review_text=review,
    ai_reply=reply,
    status="AUTO"
)