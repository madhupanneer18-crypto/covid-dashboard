import pandas as pd
import matplotlib.pyplot as plt

# FIX: force correct column separation
df = pd.read_csv("dataset/covid19.csv", sep=",")

# If still wrong, split manually
if len(df.columns) == 1:
    df = df[df.columns[0]].str.split(",", expand=True)
    df.columns = ["date", "location", "total_cases", "total_deaths"]

# Convert data types
df["total_cases"] = pd.to_numeric(df["total_cases"])
df["total_deaths"] = pd.to_numeric(df["total_deaths"])

# -------------------------------
# Task 1: Daily Cases (India)
# -------------------------------
india = df[df["location"] == "India"]

plt.plot(india["date"], india["total_cases"])
plt.title("India Daily Cases")
plt.xticks(rotation=45)
plt.savefig("screenshots/daily_cases.png")
plt.show()

# -------------------------------
# Task 2: Region Comparison
# -------------------------------
region = df.groupby("location")["total_cases"].max()

region.plot(kind="bar")
plt.title("Total Cases by Country")
plt.savefig("screenshots/region.png")
plt.show()

# -------------------------------
# Task 3: Death Rate
# -------------------------------
df["death_rate"] = (df["total_deaths"] / df["total_cases"]) * 100

death = df.groupby("location")["death_rate"].max()

death.plot(kind="bar")
plt.title("Death Rate")
plt.savefig("screenshots/death.png")
plt.show()

print("✅ Done")