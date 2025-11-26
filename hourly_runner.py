import sys
import os

print("Executable:", sys.executable)
print("Current working dir:", os.getcwd())
print("Sys path:", sys.path)

import schedule
import time
import subprocess
import datetime

def run_script():
    print(f"[INFO] Running follower tracking script at {time.strftime('%Y-%m-%d %H:%M:%S')}")
    subprocess.run([sys.executable, "track_followers.py"])

# Schedule to run every hour
# schedule.every().hour.at(":00").do(run_script) # uncomment this line and replace when below testing works
schedule.every(1).minute.at(":00").do(run_script) # this was used for testing

# Will run every hour on the hour e.g. 13:00, 14:00, 15:00, etc.

# # TEMP: Schedule to run once in the next minute for testing
# next_minute = (datetime.datetime.now() + datetime.timedelta(minutes=1)).strftime("%H:%M")
# schedule.every().day.at(next_minute).do(run_script)

# print(f"[TEST] Scheduled to run at {next_minute}")
# print(f"[TEST] Scheduler is running. Will run at {next_minute}")

print("[INFO] Scheduler is running. Will log once a minute at :00")

while True:
    schedule.run_pending()
    time.sleep(1) # Check every 60 seconds