import instaloader
import csv
from datetime import datetime

USERNAME = 'helenaforddd'

def get_instagram_followers(username):
    loader = instaloader.Instaloader()

    # Optionally login for private data or better access
    # loader.login("your_ig_username", "your_password")

    profile = instaloader.Profile.from_username(loader.context, username)
    return profile.followers

def log_follower_count(count):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    print(f"[INFO] Logging to CSV: {timestamp}, {count}")

    with open('follower_log.csv', 'a', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow([timestamp, count])
        # print(f"{timestamp}: {count} followers")
        print("[INFO] Done writing to CSV.")

if __name__ == '__main__':
    count = get_instagram_followers(USERNAME)
    if count is None or count <= 0:
        print("[WARNING] Invalid follower count returned. Skipping log.")
    else:
        log_follower_count(count)
