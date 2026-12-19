"""
Name: Leeja Sahu
Roll Number: Ru-25-10749
Unit: Unit 4
Question: 4.2 - Structured Data ETL Pipeline (CSV -> JSON, XML, HTML)
"""
import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

def run_etl(base_dir: Path, threshold: int = 80):
    csv_file = base_dir / "students.csv"
    rows = []
    with open(csv_file, "r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            row["Score"] = int(row["Score"])
            rows.append(row)

    by_branch = defaultdict(list)
    for r in rows:
        by_branch[r["Branch"]].append(r["Score"])

    stats = {
        branch: {
            "count": len(scores),
            "min": min(scores),
            "max": max(scores),
            "mean": round(sum(scores) / len(scores), 2),
        }
        for branch, scores in by_branch.items()
    }

    filtered = [r for r in rows if r["Score"] >= threshold]

    with open(base_dir / "cleaned_students.json", "w", encoding="utf-8") as f:
        json.dump({"threshold": threshold, "stats": stats, "records": filtered}, f, indent=2)

    root = ET.Element("Students")
    for r in filtered:
        elem = ET.SubElement(root, "Student", id=r["ID"])
        for k in ("Name", "Branch", "Score", "Status"):
            child = ET.SubElement(elem, k)
            child.text = str(r[k])
    ET.ElementTree(root).write(base_dir / "cleaned_students.xml", encoding="utf-8", xml_declaration=True)

    html_rows = "\n".join(
        f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td><td>{r['Score']}</td><td>{r['Status']}</td></tr>"
        for r in filtered
    )
    html_doc = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>ETL Report</title>
<style>table{{border-collapse:collapse;font-family:sans-serif}}th,td{{border:1px solid #ccc;padding:8px}}th{{background:#1f2937;color:#fff}}</style>
</head><body><h2>Filtered Students (Score >= {threshold})</h2>
<table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>{html_rows}</table></body></html>"""
    (base_dir / "report.html").write_text(html_doc, encoding="utf-8")
    print("ETL complete. Filtered count:", len(filtered), "Stats:", stats)

if __name__ == "__main__":
    run_etl(Path(__file__).resolve().parent)
