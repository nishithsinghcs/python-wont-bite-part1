# Python Won't Bite, Part 1
# Chapter 25: Reading the Logs
# Project: server log -> parsed events -> incident report

# ======================================================================
# Step 1: The Log File
# ======================================================================
LOG_LINES = """2026-03-14 09:01:12 INFO  auth     user ana signed in
2026-03-14 09:03:44 INFO  search   query="winter coat" results=42
2026-03-14 09:07:02 WARN  cache    miss rate 61% on product index
2026-03-14 09:12:31 ERROR payment  gateway timeout after 30s
2026-03-14 09:12:58 ERROR payment  gateway timeout after 30s
2026-03-14 10:01:05 INFO  auth     user ben signed in
2026-03-14 10:04:19 ERROR search   index unavailable
2026-03-14 10:22:40 WARN  cache    miss rate 58% on product index
2026-03-14 11:15:09 ERROR payment  gateway timeout after 30s
2026-03-14 11:16:44 ERROR payment  card declined code=51
2026-03-14 11:48:03 INFO  auth     user cora signed in
2026-03-14 14:02:55 ERROR search   index unavailable
2026-03-14 14:03:21 CRITICAL db     connection pool exhausted
2026-03-14 14:09:37 INFO  auth     user dev signed in"""

with open("server.log", "w") as f:
    f.write(LOG_LINES + "\n")

print("Wrote server.log with", len(LOG_LINES.splitlines()), "lines.")


# ======================================================================
# Step 2: Parse Every Line
# ======================================================================
import re

PATTERN = re.compile(
    r"(?P<date>\d{4}-\d{2}-\d{2}) "
    r"(?P<time>\d{2}:\d{2}:\d{2}) +"
    r"(?P<level>[A-Z]+) +"
    r"(?P<component>\w+) +"
    r"(?P<message>.+)"
)

entries = []
unparsed = 0

with open("server.log") as f:
    for line in f:
        line = line.rstrip("\n")
        if not line.strip():
            continue
        m = PATTERN.match(line)
        if not m:
            unparsed += 1
            continue
        row = m.groupdict()
        row["hour"] = row["time"][:2]
        entries.append(row)

print(f"Parsed {len(entries)} entries, {unparsed} unreadable.")
print("First entry:", entries[0])


# ======================================================================
# Step 3: Ask the Questions
# ======================================================================
from collections import Counter, defaultdict

by_level = Counter(e["level"] for e in entries)
by_component = Counter(e["component"] for e in entries)

problems = [e for e in entries if e["level"] in {"ERROR", "CRITICAL"}]
errors_by_hour = defaultdict(int)
for e in problems:
    errors_by_hour[e["hour"]] += 1

worst_hour = max(errors_by_hour, key=errors_by_hour.get)
repeat_messages = Counter(e["message"] for e in problems)

print("levels      :", dict(by_level))
print("problems    :", len(problems))
print("worst hour  :", worst_hour + ":00", f"({errors_by_hour[worst_hour]} problems)")
print("most repeated:", repeat_messages.most_common(1)[0])


# ======================================================================
# Step 4: The Report
# ======================================================================
health = 100 - round(len(problems) / len(entries) * 100)

lines = []
lines.append("SERVER LOG REPORT")
lines.append("=" * 52)
lines.append(f"Entries parsed : {len(entries)}")
lines.append(f"Problems       : {len(problems)}  ({len(problems)/len(entries)*100:.0f}% of traffic)")
lines.append(f"Health score   : {health}/100")
lines.append("")

lines.append("By level")
lines.append("-" * 52)
for level, count in by_level.most_common():
    lines.append(f"  {level:<9} {count:>3}  {'#' * count}")
lines.append("")

lines.append("Problems by hour")
lines.append("-" * 52)
for hour in sorted(errors_by_hour):
    lines.append(f"  {hour}:00  {'*' * errors_by_hour[hour]}  ({errors_by_hour[hour]})")
lines.append("")

lines.append("Most repeated problems")
lines.append("-" * 52)
for message, count in repeat_messages.most_common(3):
    lines.append(f"  {count} x  {message}")
lines.append("")

lines.append("Components raising problems")
lines.append("-" * 52)
faulty = Counter(e["component"] for e in problems)
for component, count in faulty.most_common():
    lines.append(f"  {component:<9} {count:>3}   {count / len(problems) * 100:5.1f}%")

report = "\n".join(lines)
with open("log_report.txt", "w") as f:
    f.write(report + "\n")

print(report)


# Expected output:
#   Wrote server.log with 14 lines.
#   Parsed 14 entries, 0 unreadable.
#   First entry: {'date': '2026-03-14', 'time': '09:01:12', 'level': 'INFO', 'component': 'auth', 'message': 'user ana signed in', 'hour': '09'}
#   levels      : {'INFO': 5, 'WARN': 2, 'ERROR': 6, 'CRITICAL': 1}
#   problems    : 7
#   worst hour  : 09:00 (2 problems)
#   most repeated: ('gateway timeout after 30s', 3)
#   SERVER LOG REPORT
#   ====================================================
#   Entries parsed : 14
#   Problems       : 7  (50% of traffic)
#   Health score   : 50/100
#
#   By level
#   ----------------------------------------------------
#     ERROR       6  ######
#     INFO        5  #####
#     WARN        2  ##
#     CRITICAL    1  #
#
#   Problems by hour
#   ----------------------------------------------------
#     09:00  **  (2)
#     10:00  *  (1)
#     11:00  **  (2)
#     14:00  **  (2)
#
#   Most repeated problems
#   ----------------------------------------------------
#     3 x  gateway timeout after 30s
#     2 x  index unavailable
#     1 x  card declined code=51
#
#   Components raising problems
#   ----------------------------------------------------
#     payment     4    57.1%
#     search      2    28.6%
#     db          1    14.3%
