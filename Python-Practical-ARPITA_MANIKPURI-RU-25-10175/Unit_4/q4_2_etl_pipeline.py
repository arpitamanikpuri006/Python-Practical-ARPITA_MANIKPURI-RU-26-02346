# Name: ARPITA MANIKPURI | ERP/Roll No: RU-25-10175 | Unit: 4 | Question: 4.2
# Structured Data ETL Pipeline (CSV -> JSON, XML, HTML)
import csv
import json
import xml.etree.ElementTree as ET
from statistics import mean

SRC = "students.csv"
THRESHOLD = 60

RECORDS = [
    ("S001", "Aarav",  "CSE",  78, "Active"),
    ("S002", "Diya",   "ECE",  55, "Active"),
    ("S003", "Kabir",  "CSE",  91, "Active"),
    ("S004", "Ananya", "MECH", 47, "Inactive"),
    ("S005", "Ishaan", "ECE",  66, "Active"),
    ("S006", "Saanvi", "CSE",  83, "Active"),
    ("S007", "Reyansh","MECH", 72, "Active"),
    ("S008", "Myra",   "CIVIL",58, "Inactive"),
    ("S009", "Vihaan", "CIVIL",69, "Active"),
    ("S010", "Aadhya", "ECE",  88, "Active"),
    ("S011", "Arnav",  "MECH", 63, "Active"),
    ("S012", "Pari",   "CIVIL",51, "Active"),
]

def create_csv():
    with open(SRC, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["ID", "Name", "Branch", "Score", "Status"])
        w.writerows(RECORDS)

def read_csv():
    with open(SRC, newline="", encoding="utf-8") as f:
        return [{**r, "Score": float(r["Score"])} for r in csv.DictReader(f)]

def group_stats(rows):
    groups = {}
    for r in rows:
        groups.setdefault(r["Branch"], []).append(r["Score"])
    return {b: {"count": len(s), "mean": round(mean(s), 2),
                "min": min(s), "max": max(s)} for b, s in groups.items()}

def export_json(rows, path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=4)

def export_xml(rows, path):
    root = ET.Element("students")
    for r in rows:
        el = ET.SubElement(root, "student", id=r["ID"])
        for key in ("Name", "Branch", "Score", "Status"):
            ET.SubElement(el, key.lower()).text = str(r[key])
    ET.indent(ET.ElementTree(root), space="    ")
    ET.ElementTree(root).write(path, encoding="utf-8", xml_declaration=True)

def export_html(rows, stats, path):
    head = "".join(f"<th>{h}</th>" for h in ("ID", "Name", "Branch", "Score", "Status"))
    body = "".join(
        f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td>"
        f"<td>{r['Score']:.0f}</td><td>{r['Status']}</td></tr>\n" for r in rows)
    srows = "".join(f"<tr><td>{b}</td><td>{s['count']}</td><td>{s['mean']}</td>"
                    f"<td>{s['min']:.0f}</td><td>{s['max']:.0f}</td></tr>\n"
                    for b, s in stats.items())
    html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>Student Report</title>
<style>
body{{font-family:Arial,sans-serif;margin:30px;background:#f7f9fc}}
h1{{color:#2c3e50}} table{{border-collapse:collapse;margin-bottom:30px;width:70%}}
th{{background:#2c3e50;color:#fff;padding:8px}} td{{border:1px solid #ccd;padding:8px;text-align:center}}
tr:nth-child(even){{background:#eef3fa}}
</style></head><body>
<h1>Filtered Students (Score &gt;= {THRESHOLD})</h1>
<table><tr>{head}</tr>
{body}</table>
<h1>Branch Statistics</h1>
<table><tr><th>Branch</th><th>Count</th><th>Mean</th><th>Min</th><th>Max</th></tr>
{srows}</table>
</body></html>"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)

if __name__ == "__main__":
    create_csv()
    data = read_csv()
    stats = group_stats(data)
    print("Branch statistics:")
    for b, s in stats.items():
        print(f"  {b:<6} {s}")
    filtered = [r for r in data if r["Score"] >= THRESHOLD]
    print(f"\n{len(filtered)} of {len(data)} records meet the threshold {THRESHOLD}.")
    export_json(filtered, "students_clean.json")
    export_xml(filtered, "students_clean.xml")
    export_html(filtered, stats, "students_report.html")
    print("Exported: students_clean.json, students_clean.xml, students_report.html")
