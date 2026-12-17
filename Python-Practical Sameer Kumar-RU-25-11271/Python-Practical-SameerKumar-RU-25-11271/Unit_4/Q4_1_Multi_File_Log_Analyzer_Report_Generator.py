# Name        : Sameer Kumar
# Roll Number : RU-25-11271
# Unit        : 4 - File Handling & Introduction to NumPy
# Question    : 4.1 - Multi-File Log Analyzer & Report Generator

import os
import re
from collections import Counter
from datetime import datetime

BASE = os.path.dirname(os.path.abspath(__file__))
LOG, REPORT, AUDIT = (os.path.join(BASE, f) for f in ("server.log", "report.txt", "audit.txt"))

SAMPLE_LINES = [
    "2026-12-01 08:00:01 INFO Server started on port 8080",
    "2026-12-01 08:00:05 INFO Database connection established",
    "2026-12-01 08:01:12 INFO User login successful for user admin",
    "2026-12-01 08:03:45 WARNING High memory usage detected on server",
    "2026-12-01 08:05:10 INFO Request received for page home",
    "2026-12-01 08:06:22 ERROR Database query failed due to timeout",
    "2026-12-01 08:07:30 INFO User login successful for user rahul",
    "2026-12-01 08:09:02 WARNING Slow response detected for page reports",
    "2026-12-01 08:10:15 ERROR Failed to send email notification",
    "2026-12-01 08:12:40 INFO Request received for page dashboard",
    "2026-12-01 08:14:03 INFO Cache cleared successfully",
    "2026-12-01 08:15:50 WARNING Disk space running low on server",
    "2026-12-01 08:17:21 INFO User logout successful for user rahul",
    "2026-12-01 08:19:09 ERROR Database connection lost",
    "2026-12-01 08:19:30 INFO Database connection established",
    "2026-12-01 08:21:44 INFO Request received for page profile",
    "2026-12-01 08:23:18 WARNING Invalid login attempt detected for user guest",
    "2026-12-01 08:25:00 INFO Backup completed successfully",
    "2026-12-01 08:27:36 ERROR Failed to load configuration file",
    "2026-12-01 08:29:12 INFO Request received for page home",
    "2026-12-01 08:31:55 INFO User login successful for user priya",
    "2026-12-01 08:33:20 WARNING High memory usage detected on server",
    "2026-12-01 08:35:48 INFO Server health check passed",
    "2026-12-01 08:38:01 ERROR Request timeout for page reports",
    "2026-12-01 08:40:00 INFO Server shutdown initiated",
]

# 1) write mode 'w' - generate the log file
with open(LOG, "w") as f:
    f.write("\n".join(SAMPLE_LINES) + "\n")

# 2) read mode 'r' - parse the log file
with open(LOG, "r") as f:
    content = f.read()

lines = content.splitlines()
total_lines = len(lines)
total_words = len(content.split())
total_chars = len(content)

levels = Counter()
word_counter = Counter()
for line in lines:
    parts = line.split(" ", 3)  # date, time, LEVEL, message
    levels[parts[2]] += 1
    for w in re.findall(r"[a-zA-Z]+", parts[3].lower()):
        word_counter[w] += 1
top5 = word_counter.most_common(5)

# 3) write mode 'w' - formatted report
with open(REPORT, "w") as f:
    f.write("=" * 50 + "\n         SERVER LOG ANALYSIS REPORT\n" + "=" * 50 + "\n")
    f.write(f"Source file      : server.log\n")
    f.write(f"Total lines      : {total_lines}\n")
    f.write(f"Total words      : {total_words}\n")
    f.write(f"Total characters : {total_chars}\n\n")
    f.write("Severity level counts:\n")
    for lvl in ("INFO", "WARNING", "ERROR"):
        f.write(f"  {lvl:<8}: {levels[lvl]}\n")
    f.write("\nTop 5 most frequent words (message text):\n")
    for i, (w, c) in enumerate(top5, 1):
        f.write(f"  {i}. {w:<15} {c}\n")

# 4) append mode 'a' - audit trail
with open(AUDIT, "a") as f:
    f.write(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} - Log analysis executed "
            f"({total_lines} lines analysed)\n")

# show the results on screen too
with open(REPORT, "r") as f:
    print(f.read())
print("Report saved to report.txt; execution logged in audit.txt")
