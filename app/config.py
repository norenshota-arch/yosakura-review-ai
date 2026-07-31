import os
from dotenv import load_dotenv


load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

CHECK_INTERVAL = 300      # 5分
AUTO_REPLY_STAR = 4        # ★4以上自動返信
AUTO_POST = True           # 開発中はFalse、本番はTrue