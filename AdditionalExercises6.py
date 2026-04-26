import pandas as pd
import numpy as np
import re
import os

# =========================
# LOAD DATASET (SAFE)
# =========================

file_path = "Most Popular Programming Languages.csv"

if not os.path.exists(file_path):
    raise FileNotFoundError(
        f"CSV not found. Current folder files: {os.listdir()}"
    )

df = pd.read_csv(file_path)

# fix column name issues
df.columns = df.columns.str.strip()
df['Month'] = pd.to_datetime(df['Month'], errors='coerce')

# =========================
# LANGUAGE ASSIGNMENT
# =========================

student_id = "YOUR_ID_291"

digits = re.findall(r'\d', student_id)
last3 = int("".join(digits[-3:]))
index = last3 % 10

languages = sorted([
    'C#', 'Flutter', 'Java', 'JavaScript', 'Matlab',
    'PhP', 'Python', 'React', 'Swift', 'TypeScript'
])

lang_A = languages[index]
lang_B = languages[(index + 1) % 10]

print("Assigned Language A:", lang_A)
print("Assigned Language B:", lang_B)

# =========================
# FIND COLUMNS SAFELY
# =========================

def find_col(lang):
    for c in df.columns:
        if lang.lower() in c.lower():
            return c
    raise ValueError(f"Column for {lang} not found. Available columns: {df.columns}")

col_A = find_col(lang_A)
col_B = find_col(lang_B)

# ensure numeric
df[col_A] = pd.to_numeric(df[col_A], errors='coerce')
df[col_B] = pd.to_numeric(df[col_B], errors='coerce')

# =========================
# PART 1: GROWTH ANALYSIS
# =========================

part1 = df[['Month', col_A]].copy()
part1.rename(columns={col_A: "Popularity"}, inplace=True)

part1["Growth_Rate"] = part1["Popularity"].pct_change() * 100
part1["Moving_Avg"] = part1["Popularity"].rolling(3).mean()
part1["Moving_STD"] = part1["Popularity"].rolling(3).std()

# clean NaN growth
part1["Growth_Rate"] = part1["Growth_Rate"].fillna(0)

part1["Phase"] = np.select(
    [
        part1["Growth_Rate"] > 5,
        part1["Growth_Rate"] < -5
    ],
    ["Growth", "Decline"],
    default="Stable"
)

print("\n--- PART 1 SUMMARY ---")
print(part1.describe())
print(part1["Phase"].value_counts())

overall_growth = (
    (part1["Popularity"].iloc[-1] - part1["Popularity"].iloc[0])
    / part1["Popularity"].iloc[0]
) * 100

print("Overall Growth %:", overall_growth)

# =========================
# PART 2: LIFECYCLE
# =========================

part2 = part1.copy()

mean_g = part2["Growth_Rate"].mean()
std_g = part2["Growth_Rate"].std()

part2["Lifecycle_Phase"] = np.select(
    [
        part2["Growth_Rate"] > mean_g,
        (part2["Growth_Rate"] > 0) & (part2["Growth_Rate"] <= mean_g),
        part2["Growth_Rate"].abs() <= 1,
        part2["Growth_Rate"] < -std_g
    ],
    ["Growth", "Introduction", "Maturity", "Decline"],
    default="Maturity"
)

print("\n--- PART 2 SUMMARY ---")
print(part2["Lifecycle_Phase"].value_counts())
print("Dominant Stage:", part2["Lifecycle_Phase"].value_counts().idxmax())

# =========================
# PART 3: COMPARISON
# =========================

comp = df[['Month', col_A, col_B]].copy()
comp.columns = ['Month', 'A', 'B']

comp = comp.dropna()

mean_A, mean_B = comp['A'].mean(), comp['B'].mean()
std_A, std_B = comp['A'].std(), comp['B'].std()
median_A, median_B = comp['A'].median(), comp['B'].median()

correlation = np.corrcoef(comp['A'], comp['B'])[0,1]

dominance_ratio = (comp['A'] > comp['B']).mean() * 100

rpi = mean_A / (mean_A + mean_B) * 100

summary = pd.DataFrame({
    "Metric": ["Mean", "Median", "Std"],
    "A": [mean_A, median_A, std_A],
    "B": [mean_B, median_B, std_B]
})

print("\n--- PART 3 SUMMARY ---")
print(summary)
print("Correlation:", correlation)
print("Dominance Ratio:", dominance_ratio)
print("RPI:", rpi)