import schedule
import time
from script import run_stock_job
from datetime import datetime

def job_wrapper():
    """Wrapper to add logging"""
    print(f"[{datetime.now()}] Starting stock ticker extraction...")
    try:
        run_stock_job()
        print(f"[{datetime.now()}] ✅ Job completed successfully!")
    except Exception as e:
        print(f"[{datetime.now()}] ❌ Job failed: {e}")

# CHOOSE ONE SCHEDULE (comment out the others):

# Option 1: For testing - runs every minute
schedule.every().minute.do(job_wrapper)

# Option 2: For production - runs daily at midnight
# schedule.every().day.at("00:00").do(job_wrapper)

# Option 3: For production - runs daily at 4 PM (market close)
# schedule.every().day.at("16:00").do(job_wrapper)

print("Scheduler started. Press Ctrl+C to stop.")
print(f"Next scheduled run: {schedule.next_run()}")

while True:
    schedule.run_pending()  # ← Fixed! Added ()
    time.sleep(1)