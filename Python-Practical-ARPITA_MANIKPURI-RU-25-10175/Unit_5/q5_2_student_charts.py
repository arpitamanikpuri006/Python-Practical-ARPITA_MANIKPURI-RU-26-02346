# Name: ARPITA MANIKPURI | ERP/Roll No: RU-25-10175 | Unit: 5 | Question: 5.2
# Multi-Chart Student Performance Report
import matplotlib
matplotlib.use("Agg")          # headless-safe backend
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

np.random.seed(7)
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]
names = [f"Student_{i:02d}" for i in range(1, 23)]   # 22 students
marks = np.random.randint(35, 101, size=(len(names), len(subjects)))
df = pd.DataFrame(marks, columns=subjects, index=names)
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (5 * 100) * 100

def grade(p):
    if p >= 90: return "A"
    if p >= 75: return "B"
    if p >= 60: return "C"
    if p >= 40: return "D"
    return "F"
df["Grade"] = df["Percentage"].apply(grade)

subject_avgs = df[subjects].mean().round(2)
print("Subject averages:\n", subject_avgs, sep="")
print("\nGrade distribution:\n", df["Grade"].value_counts().sort_index(), sep="")

# (a) Grouped/coloured bar chart with value labels
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(subjects, subject_avgs, color=["#4C72B0", "#55A868", "#C44E52", "#8172B2", "#CCB974"])
ax.bar_label(bars, fmt="%.1f", padding=3)
ax.set_title("Average Marks per Subject", fontsize=14)
ax.set_ylabel("Average marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", linestyle="--", alpha=0.6)
ax.legend(bars, subjects, title="Subjects", loc="upper right")
fig.tight_layout()
fig.savefig("bar_subject_averages.png", dpi=300)
plt.close(fig)

# (b) Pie chart of grade distribution, exploded top slice
grades = ["A", "B", "C", "D", "F"]
counts = df["Grade"].value_counts().reindex(grades, fill_value=0)
explode = [0.1 if c == counts.max() else 0 for c in counts]
fig, ax = plt.subplots(figsize=(7, 7))
ax.pie(counts, labels=grades, autopct="%1.1f%%", explode=explode, startangle=90,
       colors=["#2ecc71", "#3498db", "#f1c40f", "#e67e22", "#e74c3c"])
ax.set_title("Grade Distribution (%)", fontsize=14)
ax.legend(grades, title="Grades", loc="best")
fig.savefig("pie_grade_distribution.png", dpi=300)
plt.close(fig)

# (c) Histogram of overall percentages
fig, ax = plt.subplots(figsize=(9, 5))
ax.hist(df["Percentage"], bins=8, color="#4C72B0", edgecolor="black")
ax.set_title("Distribution of Overall Percentages", fontsize=14)
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of students")
ax.grid(alpha=0.5, linestyle="--")
ax.legend(["Students"])
fig.tight_layout()
fig.savefig("hist_overall_percentage.png", dpi=300)
plt.close(fig)

df.to_csv("student_performance.csv")
print("\nCharts saved: bar_subject_averages.png, pie_grade_distribution.png, hist_overall_percentage.png")
