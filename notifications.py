import http.client
import os
import time
import urllib.parse
from datetime import datetime, timedelta
from pathlib import Path

import arrow
import schedule
from dotenv import load_dotenv

# Reads the .env file next to this script
load_dotenv()

PUSHOVER_API_TOKEN = os.environ["PUSHOVER_API_TOKEN"]
PUSHOVER_USER_TOKEN = os.environ["PUSHOVER_USER_TOKEN"]


def notify(title: str, message: str):
    conn = http.client.HTTPSConnection("api.pushover.net:443")
    conn.request("POST", "/1/messages.json",
                 urllib.parse.urlencode({
                     "token": PUSHOVER_API_TOKEN,
                     "user": PUSHOVER_USER_TOKEN,
                     "message": message,
                     "title": title,
                     "html": 1,
                     "priority": 1,
                 }), {"Content-type": "application/x-www-form-urlencoded"})
    if conn.getresponse().getcode() != 200:
        print('failed to notify, got http response', conn.getresponse().read(), 'from pushover')


def check_obsidian_todos():
    tomorrow: str = str(datetime.today().date() + timedelta(days=1))

    todo_files = list(Path(".").rglob("*.md"))
    for path in todo_files:
        with open('./log.txt', 'a', encoding='utf-8') as log:
            with open(path, 'r', encoding='utf-8') as todo_file:
                lines: list[str] = todo_file.read().split("\n")
                for line in lines:
                    if line.find("[due::") != -1 and (
                            line.lstrip().startswith('- [ ]') or line.lstrip().startswith('	- [ ]')):
                        line_date: str = line.split('due::')[1].replace(']', '').strip()
                        if line_date <= tomorrow:
                            tag: str = line.split("#")[1].split(' ')[0]
                            message: str = line.split(tag)[1].split('[due::')[0].strip()
                            title: str = f"{tag} {arrow.get(line_date, "YYYY-MM-DD").shift(days=1).humanize(arrow.get(tomorrow, "YYYY-MM-DD"), locale='nb')}"
                            log.write(f"[{datetime.now()}] {title}: {message}\n")
                            notify(title, message)
            todo_file.close()
        log.close()


schedule.every().day.at("06:00").do(check_obsidian_todos)

while True:
    schedule.run_pending()
    time.sleep(1)
