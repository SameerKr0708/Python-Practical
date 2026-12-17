# Name        : Sameer Kumar
# Roll Number : RU-25-11271
# Unit        : 4 - File Handling & Introduction to NumPy
# Question    : 4.2 - Structured Data ETL Pipeline (CSV -> JSON & XML & HTML)

import csv
import json
import os
import xml.etree.ElementTree as ET

BASE = os.path.dirname(os.path.abspath(__file__))
path = lambda name: os.path.join(BASE, name)

THRESHOLD = 60  # keep students scoring at least this

records = [
    ("S01", "Aarav Sharma", "CSE", 88, "Pass"),
    ("S02", "Diya Patel", "CSE", 92, "Pass"),
    ("S03", "Rohan Gupta", "ECE", 55, "Pass"),
    ("S04", "Ananya Singh", "ECE", 71, "Pass"),
    ("S05", "Kabir Verma", "ME", 38, "Fail"),
    ("S06", "Isha Reddy", "ME", 64, "Pass"),
    ("S07", "Vikram Joshi", "CSE", 47, "Fail"),
    ("S08", "Meera Nair", "CE", 83, "Pass"),
    ("S09", "Arjun Mehta", "CE", 59, "Fail"),
    ("S10", "Sneha Iyer", "ECE", 95, "Pass"),
    ("S11", "Yash Kumar", "ME", 76, "Pass"),
    ("S12", "Priya Das", "CSE", 67, "Pass"),
]

# ---------- EXTRACT: create then read the CSV ----------
with open(path("students.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["ID", "Name", "Branch", "Score", "Status"])
    w.writerows(records)

with open(path("students.csv"), newline="") as f:
    rows = list(csv.DictReader(f))
for r in rows:
    r["Score"] = int(r["Score"])

# ---------- TRANSFORM: statistics + filter ----------
scores = [r["Score"] for r in rows]
print(f"Records read : {len(rows)}")
print(f"Mean score   : {sum(scores) / len(scores):.2f}")
print(f"Min / Max    : {min(scores)} / {max(scores)}")

groups = {}
for r in rows:
    groups.setdefault(r["Branch"], []).append(r["Score"])
summary = {b: {"count": len(s), "mean": round(sum(s) / len(s), 2), "min": min(s), "max": max(s)}
           for b, s in groups.items()}
print("\nPer-branch summary:")
for b, s in summary.items():
    print(f"  {b:<4} count={s['count']}  mean={s['mean']:<6} min={s['min']}  max={s['max']}")

cleaned = [r for r in rows if r["Score"] >= THRESHOLD]
print(f"\nRecords with Score >= {THRESHOLD}: {len(cleaned)}")

# ---------- LOAD: JSON ----------
with open(path("students_clean.json"), "w") as f:
    json.dump({"threshold": THRESHOLD, "summary": summary, "students": cleaned}, f, indent=4)

# ---------- LOAD: XML ----------
root = ET.Element("students", threshold=str(THRESHOLD))
for r in cleaned:
    s = ET.SubElement(root, "student", id=r["ID"])
    for key in ("Name", "Branch", "Score", "Status"):
        ET.SubElement(s, key.lower()).text = str(r[key])
tree = ET.ElementTree(root)
ET.indent(tree, space="  ")
tree.write(path("students_clean.xml"), encoding="utf-8", xml_declaration=True)

# ---------- LOAD: styled HTML ----------
html = ["<!DOCTYPE html><html><head><meta charset='utf-8'><title>Student Report</title><style>",
        "body{font-family:Arial,sans-serif;margin:30px;background:#f4f6f9}",
        "h1{color:#1f3a5f}table{border-collapse:collapse;width:80%;background:#fff}",
        "th{background:#1f3a5f;color:#fff;padding:10px}td{padding:9px;border-bottom:1px solid #ddd;text-align:center}",
        "tr:nth-child(even){background:#eef2f7}.Pass{color:#1a7f37;font-weight:bold}.Fail{color:#c0392b;font-weight:bold}",
        "</style></head><body>",
        f"<h1>Student Report (Score &ge; {THRESHOLD})</h1><table>",
        "<tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>"]
for r in cleaned:
    html.append(f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td>"
                f"<td>{r['Score']}</td><td class='{r['Status']}'>{r['Status']}</td></tr>")
html.append("</table></body></html>")
with open(path("students_report.html"), "w", encoding="utf-8") as f:
    f.write("\n".join(html))

print("\nExported: students_clean.json, students_clean.xml, students_report.html")
