# Name: ARPITA MANIKPURI | ERP/Roll No: RU-25-10175 | Unit: 4 | Question: 4.1
# Multi-File Log Analyzer & Report Generator
import re
import datetime
from collections import Counter

LOG_FILE, REPORT_FILE, AUDIT_FILE = "server.log", "report.txt", "audit.txt"

SAMPLE_LOG = """2026-12-01 08:00:01 INFO Server started on port 8080
2026-12-01 08:00:05 INFO User alice logged in successfully
2026-12-01 08:01:12 INFO Request GET /home completed in 45ms
2026-12-01 08:02:30 WARNING Disk usage at 85 percent on volume data
2026-12-01 08:03:44 INFO User bob logged in successfully
2026-12-01 08:05:10 ERROR Database connection timeout after 30 seconds
2026-12-01 08:05:12 ERROR Retry failed for database connection
2026-12-01 08:06:00 INFO Request GET /products completed in 120ms
2026-12-01 08:07:19 WARNING Memory usage above 75 percent
2026-12-01 08:08:02 INFO Cache refreshed for products list
2026-12-01 08:09:45 INFO User carol logged out
2026-12-01 08:10:33 ERROR Payment service returned status 500
2026-12-01 08:11:00 INFO Request POST /checkout completed in 210ms
2026-12-01 08:12:18 WARNING Slow query detected on orders table
2026-12-01 08:13:27 INFO Backup job started for orders database
2026-12-01 08:15:40 INFO Backup job completed successfully
2026-12-01 08:16:02 ERROR File upload failed for user dave
2026-12-01 08:17:55 INFO Request GET /profile completed in 60ms
2026-12-01 08:18:31 WARNING Certificate expires in 14 days
2026-12-01 08:19:09 INFO User erin logged in successfully
2026-12-01 08:20:44 INFO Scheduled cleanup removed 12 temp files
2026-12-01 08:21:58 ERROR Null pointer exception in report module
2026-12-01 08:22:30 INFO Request GET /reports completed in 300ms
2026-12-01 08:23:10 INFO Server health check passed"""

STOPWORDS = {"the", "a", "an", "in", "on", "for", "of", "to", "and", "at", "is", "was", "by", "user", "request"}

def generate_log():
    with open(LOG_FILE, "w", encoding="utf-8") as f:    # write mode
        f.write(SAMPLE_LOG + "\n")

def analyse(path):
    with open(path, "r", encoding="utf-8") as f:        # read mode, context manager
        lines = f.readlines()
    text = "".join(lines)
    levels = Counter(re.search(r"\b(INFO|WARNING|ERROR)\b", l).group(1)
                     for l in lines if re.search(r"\b(INFO|WARNING|ERROR)\b", l))
    words = re.findall(r"[a-zA-Z]+", text.lower())
    top5 = Counter(w for w in words if w not in STOPWORDS and len(w) > 2).most_common(5)
    return {
        "lines": len(lines),
        "words": len(text.split()),
        "chars": len(text),
        "levels": levels,
        "top5": top5,
    }

def write_report(stats):
    with open(REPORT_FILE, "w", encoding="utf-8") as f:   # write mode
        f.write("SERVER LOG ANALYSIS REPORT\n")
        f.write("=" * 40 + "\n")
        f.write(f"Total lines      : {stats['lines']}\n")
        f.write(f"Total words      : {stats['words']}\n")
        f.write(f"Total characters : {stats['chars']}\n\n")
        f.write("Severity counts:\n")
        for level in ("INFO", "WARNING", "ERROR"):
            f.write(f"  {level:<8}: {stats['levels'].get(level, 0)}\n")
        f.write("\nTop 5 frequent words:\n")
        for word, count in stats["top5"]:
            f.write(f"  {word:<12}: {count}\n")

def append_audit():
    stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(AUDIT_FILE, "a", encoding="utf-8") as f:    # append mode
        f.write(f"Analysis executed at {stamp}\n")

if __name__ == "__main__":
    generate_log()
    stats = analyse(LOG_FILE)
    write_report(stats)
    append_audit()
    print(open(REPORT_FILE, encoding="utf-8").read())
    print(f"Files created: {LOG_FILE}, {REPORT_FILE}, {AUDIT_FILE}")
