"""
Beginner AST data analysis.
All input data are simulated and intended only for learning.
Run from the project root: python scripts/analyze_ast.py
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "simulated_ast_data.csv"
OUTPUT_DIR = ROOT / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_FILE)

print("\n--- DATA OVERVIEW ---")
print(df.head())
print("\nRows and columns:", df.shape)
print("\nMissing values:\n", df.isna().sum())

print("\n--- OVERALL INTERPRETATION COUNTS ---")
interpretation_counts = df["interpretation"].value_counts()
print(interpretation_counts)

print("\n--- INTERPRETATION PERCENTAGES ---")
interpretation_percentages = (
    df["interpretation"].value_counts(normalize=True).mul(100).round(1)
)
print(interpretation_percentages)

print("\n--- RESISTANCE PERCENTAGE BY ANTIBIOTIC ---")
resistance = (
    df.assign(is_resistant=df["interpretation"].eq("Resistant"))
      .groupby("antibiotic")["is_resistant"]
      .mean()
      .mul(100)
      .round(1)
      .sort_values(ascending=False)
)
print(resistance)

print("\n--- MEAN ZONE DIAMETER BY ANTIBIOTIC ---")
mean_zone = df.groupby("antibiotic")["zone_diameter_mm"].mean().round(1)
print(mean_zone)

# Chart 1: resistance percentage by antibiotic
ax = resistance.plot(kind="bar", title="Simulated resistance percentage by antibiotic",
                     ylabel="Resistant results (%)", xlabel="Antibiotic",
                     ylim=(0, 100), rot=0)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "resistance_by_antibiotic.png", dpi=200)
plt.close()

# Chart 2: distribution of simulated S/I/R categories
ax = interpretation_counts.reindex(["Susceptible", "Intermediate", "Resistant"]).plot(
    kind="bar", title="Distribution of simulated AST interpretations",
    ylabel="Number of test results", xlabel="Interpretation", rot=0
)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "interpretation_distribution.png", dpi=200)
plt.close()

print(f"\nCharts saved in: {OUTPUT_DIR}")
print("\nReminder: these are simulated teaching data, not clinical or research findings.")
