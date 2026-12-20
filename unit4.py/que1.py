from collections import Counter
from datetime import datetime

# Create sample log file
logs = [
    "2026-12-01 INFO Server started successfully",
    "2026-12-01 WARNING High memory usage",
    "2026-12-01 ERROR Database connection failed",
    "2026-12-02 INFO User logged in",
    "2026-12-02 INFO Server running normally",
    "2026-12-02 WARNING Disk space is low",
    "2026-12-03 ERROR File not found",
    "2026-12-03 INFO Backup completed",
    "2026-12-03 INFO User logged out",
    "2026-12-04 WARNING Slow network detected",
    "2026-12-04 ERROR Connection timeout",
    "2026-12-04 INFO System updated",
    "2026-12-05 INFO Server started",
    "2026-12-05 WARNING CPU usage is high",
    "2026-12-05 ERROR Login failed",
    "2026-12-06 INFO Report generated",
    "2026-12-06 INFO Data saved",
    "2026-12-06 WARNING Storage almost full",
    "2026-12-07 ERROR Service unavailable",
    "2026-12-07 INFO Server stopped"
]

# Write log file
with open("server.log", "w") as file:
    for line in logs:
        file.write(line + "\n")

# Read and analyze file
with open("server.log", "r") as file:
    content = file.read()

lines = content.splitlines()

total_lines = len(lines)
total_words = len(content.split())
total_characters = len(content)

# Count severity levels
severity = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

for line in lines:
    for level in severity:
        if level in line:
            severity[level] += 1

# Find top 5 frequent words
words = content.lower().split()
clean_words = [
    word.strip(".,:!?") for word in words
]
top_words = Counter(clean_words).most_common(5)

# Generate report
report = f"""
----- SERVER LOG REPORT -----

Total Lines: {total_lines}
Total Words: {total_words}
Total Characters: {total_characters}

Severity Count:
INFO: {severity['INFO']}
WARNING: {severity['WARNING']}
ERROR: {severity['ERROR']}

Top 5 Frequent Words:
{top_words}
"""

with open("report.txt", "w") as file:
    file.write(report)

# Append audit timestamp
with open("audit.txt", "a") as file:
    file.write("Executed at: " + str(datetime.now()) + "\n")

print(report)
print("Report saved in report.txt")
print("Audit timestamp saved in audit.txt")