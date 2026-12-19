"""
Name: Leeja Sahu
Roll Number: Ru-25-10749
Unit: Unit 4
Question: 4.1 - Multi-File Log Analyzer & Report Generator
"""
from collections import Counter
from datetime import datetime
from pathlib import Path

def analyze_logs(base_dir: Path):
    log_file = base_dir / "server.log"
    report_file = base_dir / "report.txt"
    audit_file = base_dir / "audit.txt"

    with open(log_file, "r", encoding="utf-8") as f:
        lines = f.readlines()

    text = "".join(lines)
    words = text.split()
    level_counts = Counter()
    for line in lines:
        for lvl in ("INFO", "WARNING", "ERROR"):
            if f"[{lvl}]" in line:
                level_counts[lvl] += 1

    cleaned = [w.strip("[].,:=()").lower() for w in words]
    top_words = Counter(cleaned).most_common(5)

    report_content = (
        f"Lines: {len(lines)}\n"
        f"Words: {len(words)}\n"
        f"Characters: {len(text)}\n"
        f"Levels: {dict(level_counts)}\n"
        f"Top 5 Words: {top_words}\n"
    )
    with open(report_file, "w", encoding="utf-8") as f:
        f.write(report_content)

    with open(audit_file, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now().isoformat()} | analyzed {log_file.name} ({len(lines)} lines)\n")

    print(report_content)

if __name__ == "__main__":
    analyze_logs(Path(__file__).resolve().parent)
