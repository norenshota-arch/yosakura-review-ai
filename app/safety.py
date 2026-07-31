DANGER_WORDS = [
    "返金",
    "食中毒",
    "異物",
    "虫",
    "髪の毛",
    "保健所",
    "警察",
    "詐欺",
    "腹痛",
    "最悪",
    "クレーム",
    "謝罪",
    "キャンセル",
]


def is_danger_review(review):

    text = review["text"]

    for word in DANGER_WORDS:
        if word in text:
            return True

    return False