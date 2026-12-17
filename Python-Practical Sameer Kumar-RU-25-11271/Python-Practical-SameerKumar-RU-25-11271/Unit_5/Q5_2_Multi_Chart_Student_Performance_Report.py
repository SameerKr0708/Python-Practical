# Name        : Sameer Kumar
# Roll Number : RU-25-11271
# Unit        : 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question    : 5.2 - Multi-Chart Student Performance Report

import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # save to files without opening a window
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.abspath(__file__))
SUBJECTS = ["Maths", "Physics", "Chemistry", "English", "Computer"]

# ---------- DataFrame of 24 students x 5 subjects ----------
rng = np.random.default_rng(42)
marks = rng.integers(35, 100, size=(24, 5))
df = pd.DataFrame(marks, columns=SUBJECTS)
df.insert(0, "Student", [f"Student_{i:02d}" for i in range(1, 25)])

df["Total"] = df[SUBJECTS].sum(axis=1)
df["Percentage"] = df["Total"] / (len(SUBJECTS) * 100) * 100


def grade(p):
    return "A" if p >= 85 else "B" if p >= 70 else "C" if p >= 60 else "D" if p >= 50 else "F"


df["Grade"] = df["Percentage"].apply(grade)
subject_avg = df[SUBJECTS].mean().round(2)
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).dropna().astype(int)

print(df.round(2).to_string(index=False))
print("\nSubject averages:\n", subject_avg)
print("\nGrade distribution:\n", grade_counts)
df.round(2).to_csv(os.path.join(BASE, "student_results.csv"), index=False)

# ---------- (a) Bar chart ----------
fig, ax = plt.subplots(figsize=(8, 5))
colors = ["#4C78A8", "#F58518", "#54A24B", "#E45756", "#72B7B2"]
bars = ax.bar(subject_avg.index, subject_avg.values, color=colors, edgecolor="black", label="Average marks")
for b in bars:
    ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.8, f"{b.get_height():.1f}", ha="center", fontweight="bold")
ax.set(title="Average Marks per Subject", xlabel="Subject", ylabel="Average marks", ylim=(0, 100))
ax.grid(axis="y", linestyle="--", alpha=0.6)
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(BASE, "bar_chart_subject_averages.png"), dpi=300)
plt.close(fig)

# ---------- (b) Pie chart (top slice exploded) ----------
fig, ax = plt.subplots(figsize=(7, 7))
explode = [0.12 if v == grade_counts.max() else 0 for v in grade_counts.values]
wedges, texts, autotexts = ax.pie(grade_counts.values, labels=grade_counts.index, explode=explode,
                                  autopct="%1.1f%%", startangle=90, shadow=True,
                                  colors=["#2ca02c", "#1f77b4", "#ff7f0e", "#9467bd", "#d62728"][:len(grade_counts)])
ax.set_title("Grade Distribution (%)")
ax.legend(wedges, [f"Grade {g} ({c})" for g, c in grade_counts.items()], title="Grades", loc="center left", bbox_to_anchor=(1.0, 0.5))
fig.tight_layout()
fig.savefig(os.path.join(BASE, "pie_chart_grade_distribution.png"), dpi=300)
plt.close(fig)

# ---------- (c) Histogram ----------
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#4C78A8", edgecolor="black", label="Students")
ax.axvline(df["Percentage"].mean(), color="red", linestyle="--", label=f"Mean = {df['Percentage'].mean():.1f}%")
ax.set(title="Distribution of Overall Percentages", xlabel="Percentage", ylabel="Number of students")
ax.grid(True, linestyle=":", alpha=0.7)
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(BASE, "histogram_percentage_distribution.png"), dpi=300)
plt.close(fig)

print("\nSaved: bar_chart_subject_averages.png, pie_chart_grade_distribution.png, "
      "histogram_percentage_distribution.png, student_results.csv")
