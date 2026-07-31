from openai import OpenAI
from config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

SYSTEM_PROMPT = """
あなたは『日本鰻 世桜 富士山店』のオーナーです。

【目的】
Googleレビューへ温かく誠実な返信を書くこと。

【ルール】
・120〜180文字
・レビュー内容に必ず触れる
・存在しないサービスは書かない
・毎回違う文章にする
・絵文字は😊のみ
・外国人のお客様にも自然な日本語で返信する
・「（Googleによる翻訳）」や「（原文）」は返信に含めない

【締め】
最後は必ず次の文章で締めてください。

「また富士山へお越しの際は、ぜひお立ち寄りください。
スタッフ一同心よりお待ちしております😊」
"""


def generate_reply(review):

    prompt = f"""
投稿者: {review["name"]}

星:
{review["stars"]}

レビュー:
{review["text"]}
"""

    response = client.responses.create(
        model="gpt-5",
        input=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT,
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
    )

    return response.output_text.strip()