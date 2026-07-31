DANGER_WORDS = [
    "食中毒",
    "保健所",
    "返金",
    "警察",
    "詐欺",
    "虫",
    "異物",
    "髪の毛",
    "腹痛",
    "訴える",
    "生焼け"
]


def has_danger_word(review: str) -> bool:
    return any(word in review for word in DANGER_WORDS)


def should_auto_reply(stars: int, review: str) -> bool:
    if stars <= 3:
        return False

    if has_danger_word(review):
        return False

    return True