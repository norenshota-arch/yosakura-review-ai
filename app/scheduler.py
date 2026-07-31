import time
import schedule
import traceback
from main import run


def job():
    try:
        print("=" * 60)
        print("レビュー確認開始")
        run()
        print("レビュー確認終了")
    except Exception as e:
        print("エラー:", e)
        traceback.print_exc()


job()

schedule.every(5).minutes.do(job)

while True:
    schedule.run_pending()
    time.sleep(1)