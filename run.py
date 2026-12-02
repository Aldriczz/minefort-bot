import subprocess
import time
from pathlib import Path

STOP_FILE = Path("stop.txt")

while not STOP_FILE.exists():
    with open("bot.log", "a") as log:
        subprocess.run(["python", "index.py"], stdout=log, stderr=subprocess.STDOUT)
    time.sleep(10)   