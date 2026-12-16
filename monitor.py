import psutil
from datetime import datetime

cpu = psutil.cpu_percent(interval=1)
memory = psutil.virtual_memory().percent
disk = psutil.disk_usage("/").percent

print(f"CPU: {cpu}%")
print(f"Memory: {memory}%")
print(f"Disk: {disk}%")

if disk > 90:
    print("Warning: disk almost full!")
if memory > 80:
    print("Warning: memory usage is high!")
if cpu > 90:
    print("Warning: CPU usage is high!")

now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

with open("report.txt", "a") as file:
    file.write(f"{now} | CPU: {cpu}% | Memory: {memory}% | Disk: {disk}%\n")

print("Report saved!")