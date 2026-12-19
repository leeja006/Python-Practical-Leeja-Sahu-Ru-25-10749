"""
Name: Leeja Sahu
Roll Number: Ru-25-10749
Unit: Unit 5
Question: 5.2 - Multi-Chart Student Performance Report
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def grade_from_pct(p: float) -> str:
    if p >= 90: return "A"
    if p >= 80: return "B"
    if p >= 70: return "C"
    if p >= 60: return "D"
    return "F"

def main():
    out_dir = Path(__file__).resolve().parent
    rng = np.random.default_rng(42)
    subjects = ["Math", "Physics", "CS", "English", "Electronics"]
    scores = rng.integers(52, 99, size=(24, len(subjects)))
    df = pd.DataFrame(scores, columns=subjects)
    df["Total"] = df[subjects].sum(axis=1)
    df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100
    df["Grade"] = df["Percentage"].apply(grade_from_pct)

    # (a) Bar Chart
    avgs = df[subjects].mean()
    fig, ax = plt.subplots(figsize=(8, 5), dpi=300)
    bars = ax.bar(subjects, avgs.values, color=["#2563eb", "#0d9488", "#7c3aed", "#d97706", "#db2777"])
    ax.set_title("Average Marks per Subject")
    ax.set_ylabel("Average Score")
    ax.set_ylim(0, 110)
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    for bar in bars:
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width() / 2, h + 1.5, f"{h:.1f}", ha="center", fontsize=9)
    fig.tight_layout()
    fig.savefig(out_dir / "subject_averages_bar.png", dpi=300)
    plt.close(fig)

    # (b) Pie Chart
    grade_counts = df["Grade"].value_counts()
    explode = [0.08 if i == 0 else 0.0 for i in range(len(grade_counts))]
    fig, ax = plt.subplots(figsize=(7, 5), dpi=300)
    ax.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%", explode=explode, startangle=140)
    ax.set_title("Grade Distribution")
    ax.legend(title="Grades", loc="upper right")
    fig.tight_layout()
    fig.savefig(out_dir / "grade_distribution_pie.png", dpi=300)
    plt.close(fig)

    # (c) Histogram
    fig, ax = plt.subplots(figsize=(8, 5), dpi=300)
    ax.hist(df["Percentage"], bins=8, color="#0284c7", edgecolor="white")
    ax.set_title("Overall Percentage Distribution")
    ax.set_xlabel("Percentage (%)")
    ax.set_ylabel("Student Count")
    ax.grid(True, linestyle="--", alpha=0.5)
    fig.tight_layout()
    fig.savefig(out_dir / "percentage_histogram.png", dpi=300)
    plt.close(fig)
    print("Saved 3 charts in", out_dir)

if __name__ == "__main__":
    main()
