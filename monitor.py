import psutil
import time
from datetime import datetime

while True:
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage("/").percent
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print(f"{now} | CPU: {cpu}% | Memory: {memory}% | Disk: {disk}%")

    if disk > 90:
        print("Warning: disk almost full!")
    if memory > 80:
        print("Warning: memory usage is high!")
    if cpu > 90:
        print("Warning: CPU usage is high!")

    with open("report.txt", "a") as file:
        file.write(f"{now} | CPU: {cpu}% | Memory: {memory}% | Disk: {disk}%\n")

    time.sleep(60)