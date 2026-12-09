"""
=============================================================================
 PROJECT: EXPLORATORY DATA ANALYSIS (EDA) OF A KAGGLE DATASET - TITANIC
=============================================================================
Setup (once):   pip install pandas matplotlib
Run:            python eda_kaggle_titanic.py

What is EDA?
  EDA = "Exploratory Data Analysis". Before building any model or report,
  you LOOK at the data and ask simple questions:
    * What is in this table?           (rows, columns, types)
    * What is missing or broken?       (missing values, odd values)
    * How do groups differ?            (groupby)
    * What does it look like?          (plots)
    * What did I learn?                (observations backed by numbers)

The dataset
  Kaggle "Titanic - Machine Learning from Disaster"
  https://www.kaggle.com/competitions/titanic/data   (file: train.csv)
  One row = one passenger. 891 passengers. The question everyone asks:
  "Who survived, and why?"

  The file is already saved as  data/titanic.csv  next to this script.
  (If it is missing, the script downloads a public copy of the same file.)

  Column meanings
    Survived   0 = died, 1 = survived        <- the thing we want to explain
    Pclass     ticket class: 1 = 1st (rich), 2 = 2nd, 3 = 3rd (cheapest)
    Sex        male / female
    Age        age in years (some are missing!)
    SibSp      number of siblings + spouses on board
    Parch      number of parents + children on board
    Fare       ticket price
    Cabin      cabin number (mostly missing!)
    Embarked   port: C = Cherbourg, Q = Queenstown, S = Southampton

Part A  Load the data and take a first look
Part B  Clean missing values
Part C  Summarise groups with groupby
Part D  Two plots
Part E  5 evidence-based observations  (the VALIDATION RULE)
Part F  Turn this file into a Jupyter notebook (the EVIDENCE TO SAVE)

Notebook-ready:
  Every "# %%" line below starts a CELL. In VS Code you will see
  "Run Cell" above each one - you can run the file cell by cell, just like
  a Jupyter notebook. Part F explains how to save it as a real .ipynb.
"""

# %%
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# True  -> show each chart in a window (close it to continue)
# False -> only save the PNG files, no windows
SHOW_PLOTS = True

# The folder of this file. (Inside Jupyter there is no __file__, so we
# fall back to the folder the notebook is running in.)
try:
    HERE = Path(__file__).parent
except NameError:
    HERE = Path.cwd()

DATA_FILE = HERE / "data" / "titanic.csv"
PLOTS_DIR = HERE / "plots"
PLOTS_DIR.mkdir(exist_ok=True)

# A public copy of Kaggle's train.csv, used only if data/titanic.csv is missing
BACKUP_URL = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"


# A small helper that prints a big heading, so the output is easy to read.
def section(title):
    print(f"\n{'=' * 70}\n{title}\n{'=' * 70}")


# Show all columns when printing a table (instead of "...")
pd.set_option("display.width", 120)
pd.set_option("display.max_columns", 20)


# #############################################################################
# PART A - LOAD THE DATA AND TAKE A FIRST LOOK
# #############################################################################


# %%
# =============================================================================
# 1. LOAD THE CSV
# =============================================================================
section("1. Load the CSV")

if DATA_FILE.exists():
    raw = pd.read_csv(DATA_FILE)
    print("Loaded from:", DATA_FILE)
else:
    # pandas can read a CSV straight from a web address
    print("data/titanic.csv not found - downloading a public copy...")
    raw = pd.read_csv(BACKUP_URL)
    DATA_FILE.parent.mkdir(exist_ok=True)
    raw.to_csv(DATA_FILE, index=False)
    print("Saved to:", DATA_FILE)

# ALWAYS keep the raw data untouched and clean a COPY.
# Then you can always compare "before" and "after".
df = raw.copy()


# %%
# =============================================================================
# 2. FIRST LOOK: SHAPE, HEAD, TYPES
# =============================================================================
section("2. First look: shape, head, types")

rows, cols = df.shape
print(f"Rows: {rows}   Columns: {cols}")      # 891 passengers, 12 columns

print("\nFirst 5 rows:")
print(df.head())

# dtypes tells you what pandas THINKS each column is.
#   int64 / float64 = numbers,  object = text
print("\nColumn types:")
print(df.dtypes)


# %%
# =============================================================================
# 3. QUICK STATISTICS WITH describe()
# =============================================================================
section("3. Quick statistics with describe()")

# describe() gives count, mean, min, max, quartiles for every NUMBER column.
# Read it like a detective:
#   * count of Age is LESS than 891  -> some ages are missing
#   * mean of Survived = 0.38        -> 38% survived (mean of 0/1 = percent of 1s)
#   * max Fare is much bigger than the 75% value -> a few very expensive tickets
print(df.describe().round(2))

# For TEXT columns use include="object": count, unique, most common (top)
print("\nText columns:")
print(df.describe(include="object"))


# %%
# =============================================================================
# 4. COUNTING VALUES IN A COLUMN
# =============================================================================
section("4. Counting values with value_counts()")

print("Survived (0 = died, 1 = survived):")
print(df["Survived"].value_counts())

# normalize=True gives proportions instead of counts. * 100 -> percent
print("\nTicket class, in percent:")
print((df["Pclass"].value_counts(normalize=True).sort_index() * 100).round(1))

# dropna=False also counts the missing values (shown as NaN)
print("\nPort of embarkation (including missing):")
print(df["Embarked"].value_counts(dropna=False))


# #############################################################################
# PART B - CLEAN MISSING VALUES
# #############################################################################


# %%
# =============================================================================
# 5. FIND THE MISSING VALUES
# =============================================================================
section("5. Find the missing values")

# isna() -> True where a value is missing. sum() counts the Trues per column.
missing = pd.DataFrame({
    "missing": df.isna().sum(),
    "percent": (df.isna().mean() * 100).round(1),
})
missing = missing[missing["missing"] > 0].sort_values("missing", ascending=False)
print(missing)

# Typical result:
#   Cabin     687 missing  (77%)  -> almost empty
#   Age       177 missing  (20%)  -> a lot, but most rows still have it
#   Embarked    2 missing  (0.2%) -> tiny
#
# Each column needs a DIFFERENT decision. There is no single right answer;
# what matters is that you choose for a reason and WRITE the reason down.


# %%
# =============================================================================
# 6. EMBARKED: ONLY 2 MISSING -> FILL WITH THE MOST COMMON PORT
# =============================================================================
section("6. Embarked: fill with the most common value (mode)")

# mode() returns the most common value(s). [0] takes the first one.
most_common_port = df["Embarked"].mode()[0]
print("Most common port:", most_common_port)      # S = Southampton

# With only 2 missing out of 891, any sensible choice barely changes results.
df["Embarked"] = df["Embarked"].fillna(most_common_port)
print("Missing Embarked now:", df["Embarked"].isna().sum())


# %%
# =============================================================================
# 7. CABIN: 77% MISSING -> DON'T GUESS, KEEP ONLY "HAS A CABIN?"
# =============================================================================
section("7. Cabin: too much missing -> make a yes/no column, drop the rest")

# Guessing 687 cabin numbers would be inventing data. Instead we keep the
# information we DO have: was a cabin recorded or not?
# notna() -> True if a value exists. astype(int) turns True/False into 1/0.
df["HasCabin"] = df["Cabin"].notna().astype(int)
df = df.drop(columns=["Cabin"])

print(df["HasCabin"].value_counts())
print("Cabin column dropped. Columns now:", list(df.columns))


# %%
# =============================================================================
# 8. AGE: 20% MISSING -> FILL WITH THE MEDIAN OF SIMILAR PASSENGERS
# =============================================================================
section("8. Age: fill with the median of the same Sex + Pclass group")

# Option 1 (simple):  fill every missing age with the overall median.
# Option 2 (better):  fill with the median of passengers who are SIMILAR.
#   1st-class passengers were older than 3rd-class ones, and men older than
#   women, so a 3rd-class woman should get a 3rd-class-woman age.
#
# Why MEDIAN and not MEAN? A few very old passengers pull the mean up;
# the median (middle value) is not affected by extremes.

print("Median age per group (from the passengers whose age we know):")
print(df.groupby(["Sex", "Pclass"])["Age"].median().unstack())

# Remember WHICH ages were missing BEFORE we fill them.
# Filled ages are guesses - we must not treat them as real later (see plot 2).
df["AgeWasMissing"] = df["Age"].isna().astype(int)

# transform("median") returns the group median for EVERY row (same length as
# df), so fillna can put the right value in each missing cell.
group_median_age = df.groupby(["Sex", "Pclass"])["Age"].transform("median")
df["Age"] = df["Age"].fillna(group_median_age)

print("\nAges filled:", df["AgeWasMissing"].sum())
print("Missing Age now:", df["Age"].isna().sum())


# %%
# =============================================================================
# 9. VALIDATION - NO MISSING VALUES MAY REMAIN
# =============================================================================
section("9. Validation: no missing values remain")

total_missing = df.isna().sum().sum()       # first sum per column, then total
print("Missing values left in the whole table:", total_missing)

assert total_missing == 0, "There are still missing values!"
assert len(df) == len(raw), "We lost rows while cleaning!"
print("VALIDATION PASSED: no missing values, no rows lost")

# Save the cleaned table (open it in Excel to check)
df.to_csv(HERE / "titanic_cleaned.csv", index=False)
print("Saved titanic_cleaned.csv")


# #############################################################################
# PART C - SUMMARISE GROUPS WITH GROUPBY
# #############################################################################


# %%
# =============================================================================
# 10. SURVIVAL RATE BY ONE COLUMN
# =============================================================================
section("10. Survival rate by Sex and by Pclass")

# Trick: Survived is 0/1, so the MEAN of Survived = the survival RATE.
#   mean of [1, 0, 1, 1] = 0.75 -> 75% survived
by_sex = (
    df.groupby("Sex")
    .agg(passengers=("Survived", "count"),
         survived=("Survived", "sum"),
         survival_rate=("Survived", "mean"))
)
by_sex["survival_rate"] = (by_sex["survival_rate"] * 100).round(1)
print("By Sex:\n", by_sex)

by_class = (
    df.groupby("Pclass")
    .agg(passengers=("Survived", "count"),
         survival_rate=("Survived", "mean"),
         median_fare=("Fare", "median"))
)
by_class["survival_rate"] = (by_class["survival_rate"] * 100).round(1)
print("\nBy Pclass:\n", by_class.round(1))


# %%
# =============================================================================
# 11. SURVIVAL RATE BY TWO COLUMNS (A PIVOT TABLE)
# =============================================================================
section("11. Survival rate by Sex AND Pclass")

# Group by two columns -> one row per combination.
# unstack() turns the inner group (Pclass) into columns: a neat 2 x 3 table.
sex_class = (df.groupby(["Sex", "Pclass"])["Survived"].mean() * 100).round(1).unstack()
print(sex_class)

# pivot_table does the same thing in one call - use whichever you find clearer
# print(df.pivot_table(index="Sex", columns="Pclass", values="Survived", aggfunc="mean"))


# %%
# =============================================================================
# 12. SURVIVAL BY AGE GROUP WITH pd.cut
# =============================================================================
section("12. Survival by age group (pd.cut)")

# pd.cut puts numbers into "bins" (ranges) so we can group them.
#   (0, 12] means: more than 0, up to and including 12
bins = [0, 12, 18, 35, 60, 100]
labels = ["child 0-12", "teen 13-18", "adult 19-35", "adult 36-60", "senior 60+"]

# Use ONLY real ages here. The filled ages are guesses and would all land in
# the same few groups, making those groups look bigger than they were.
real_age = df[df["AgeWasMissing"] == 0].copy()
real_age["AgeGroup"] = pd.cut(real_age["Age"], bins=bins, labels=labels)

by_age = (
    real_age.groupby("AgeGroup", observed=True)
    .agg(passengers=("Survived", "count"), survival_rate=("Survived", "mean"))
)
by_age["survival_rate"] = (by_age["survival_rate"] * 100).round(1)
print(by_age)


# %%
# =============================================================================
# 13. FARE AND CABIN VS SURVIVAL
# =============================================================================
section("13. Fare and HasCabin vs survival")

# Median fare of those who died (0) vs survived (1)
fare_by_survived = df.groupby("Survived")["Fare"].median().round(2)
print("Median fare by Survived:\n", fare_by_survived)

cabin_rate = (df.groupby("HasCabin")["Survived"].mean() * 100).round(1)
print("\nSurvival % by HasCabin (0 = no cabin recorded):\n", cabin_rate)

# Careful! HasCabin might not CAUSE survival. Who had cabins recorded?
print("\nHasCabin % within each class:")
print((df.groupby("Pclass")["HasCabin"].mean() * 100).round(1))
# -> mostly 1st class. So HasCabin is partly just "1st class" in disguise.
#    This is "correlation is not causation" - always look one step deeper.


# #############################################################################
# PART D - TWO PLOTS
# #############################################################################


def save_and_show(filename):
    """Save the current chart to the plots folder, then show it (optional)."""
    path = PLOTS_DIR / filename
    plt.tight_layout()
    plt.savefig(path, dpi=100, bbox_inches="tight")
    print("Saved:", path)
    if SHOW_PLOTS:
        plt.show()
    plt.close()


# %%
# =============================================================================
# 14. PLOT 1 - SURVIVAL RATE BY CLASS, SPLIT BY SEX (GROUPED BAR CHART)
# =============================================================================
section("14. Plot 1: survival rate by class and sex")

# sex_class from step 11: rows = Sex, columns = Pclass.
# .T (transpose) flips it, so rows = Pclass -> one GROUP of bars per class,
# and one bar per sex inside each group.
fig, ax = plt.subplots(figsize=(8, 5))
sex_class.T.plot(kind="bar", ax=ax, color=["#d95f8b", "#3b7dd8"], width=0.7)

ax.set_title("Survival rate by ticket class and sex")
ax.set_xlabel("Ticket class")
ax.set_ylabel("Survived (%)")
ax.set_xticklabels(["1st", "2nd", "3rd"], rotation=0)
ax.set_ylim(0, 105)
ax.legend(title="Sex")
ax.grid(axis="y", alpha=0.3)

# Write the number on top of each bar so the chart is readable as evidence
for bars in ax.containers:
    ax.bar_label(bars, fmt="%.0f%%", padding=2)

save_and_show("eda_01_survival_by_class_sex.png")


# %%
# =============================================================================
# 15. PLOT 2 - AGE DISTRIBUTION: SURVIVED VS DIED (OVERLAPPING HISTOGRAMS)
# =============================================================================
section("15. Plot 2: age distribution of survivors vs non-survivors")

# Again only REAL ages. If we used filled ages, you would see a fake tall
# spike at ~25 (the median we filled in) - try it and see!
died = real_age.loc[real_age["Survived"] == 0, "Age"]
survived = real_age.loc[real_age["Survived"] == 1, "Age"]

fig, ax = plt.subplots(figsize=(8, 5))
age_bins = range(0, 85, 5)                      # 0-5, 5-10, ... 75-80
ax.hist(died, bins=age_bins, alpha=0.6, label=f"Died (n={len(died)})", color="#888888")
ax.hist(survived, bins=age_bins, alpha=0.6, label=f"Survived (n={len(survived)})", color="#2a9d8f")

ax.set_title(f"Age of passengers (only the {len(real_age)} with a recorded age)")
ax.set_xlabel("Age (years)")
ax.set_ylabel("Number of passengers")
ax.legend()
ax.grid(axis="y", alpha=0.3)

save_and_show("eda_02_age_survived_vs_died.png")


# #############################################################################
# PART E - 5 EVIDENCE-BASED OBSERVATIONS (VALIDATION RULE)
# #############################################################################


# %%
# =============================================================================
# 16. WHAT IS AN "EVIDENCE-BASED" OBSERVATION?
# =============================================================================
section("16. Writing evidence-based observations")

# BAD  (opinion):   "Women survived more."
# BAD  (vague):     "Class seems to matter a lot."
# GOOD (evidence):  "Women survived far more than men: 74.2% vs 18.9%
#                    (step 10, plot 1)."
#
# A good observation has 3 parts:
#   1. CLAIM     - one clear sentence
#   2. NUMBERS   - the actual values that prove it
#   3. SOURCE    - which table / plot the numbers come from
#
# Below, every number is CALCULATED from the data (not typed by hand), so the
# observations are always correct, even if you change the cleaning steps.

overall_rate = df["Survived"].mean() * 100
female_rate = by_sex.loc["female", "survival_rate"]
male_rate = by_sex.loc["male", "survival_rate"]
first_rate = by_class.loc[1, "survival_rate"]
third_rate = by_class.loc[3, "survival_rate"]
child_rate = by_age.loc["child 0-12", "survival_rate"]
young_adult_rate = by_age.loc["adult 19-35", "survival_rate"]
pct_age_missing = raw["Age"].isna().mean() * 100
pct_cabin_missing = raw["Cabin"].isna().mean() * 100

observations = [
    # 1. overall + sex
    f"Only {overall_rate:.1f}% of the {len(df)} passengers survived, and sex was "
    f"the biggest divider: {female_rate}% of women survived vs {male_rate}% of men "
    f"(step 10, plot 1).",

    # 2. class
    f"Ticket class mattered: {first_rate}% of 1st-class passengers survived vs "
    f"{third_rate}% in 3rd class. 1st class also paid a median fare of "
    f"{by_class.loc[1, 'median_fare']:.0f} vs {by_class.loc[3, 'median_fare']:.0f} "
    f"(step 10).",

    # 3. sex x class interaction
    f"Sex and class combine: {sex_class.loc['female', 1]}% of 1st-class women "
    f"survived, but only {sex_class.loc['male', 3]}% of 3rd-class men - and even "
    f"3rd-class women ({sex_class.loc['female', 3]}%) beat 1st-class men "
    f"({sex_class.loc['male', 1]}%) (step 11, plot 1).",

    # 4. age
    f"Children aged 0-12 survived at {child_rate}%, higher than adults aged 19-35 "
    f"({young_adult_rate}%), consistent with 'women and children first'. "
    f"Based on the {len(real_age)} passengers with a real recorded age "
    f"(step 12, plot 2).",

    # 5. data quality + caution
    f"Data quality limits the conclusions: {pct_cabin_missing:.0f}% of Cabin and "
    f"{pct_age_missing:.0f}% of Age values were missing. A recorded cabin goes with "
    f"higher survival ({cabin_rate.loc[1]}% vs {cabin_rate.loc[0]}%), but cabins were "
    f"mostly recorded for 1st class, so this reflects class, not the cabin itself "
    f"(steps 5 and 13).",
]

for number, text in enumerate(observations, start=1):
    print(f"\nObservation {number}:\n  {text}")


# %%
# =============================================================================
# 17. VALIDATION - 5 OBSERVATIONS, EACH WITH EVIDENCE
# =============================================================================
section("17. Validation: 5 evidence-based observations")

assert len(observations) >= 5, "You need at least 5 observations!"
for number, text in enumerate(observations, start=1):
    # evidence check 1: the sentence contains at least one number
    assert any(ch.isdigit() for ch in text), f"Observation {number} has no numbers!"
    # evidence check 2: the sentence says where the numbers came from
    assert "step" in text or "plot" in text, f"Observation {number} has no source!"

print(f"VALIDATION PASSED: {len(observations)} observations, all with numbers and a source")


# #############################################################################
# PART F - SAVE AS A JUPYTER NOTEBOOK (EVIDENCE TO SAVE)
# #############################################################################
#
# The task asks for a COMPLETE EDA JUPYTER NOTEBOOK (.ipynb). This file is
# already split into cells with "# %%", so converting it is easy:
#
#   Way 1 - VS Code (easiest)
#     1. Install the "Jupyter" extension in VS Code (if you don't have it).
#     2. Open this file, press Ctrl+Shift+P and choose
#        "Jupyter: Export Current Python File as Jupyter Notebook".
#     3. Save it as  eda_kaggle_titanic.ipynb  in this week3 folder.
#     4. Open the .ipynb and click "Run All" so every output and plot is
#        saved INSIDE the notebook - that is the evidence.
#
#   Way 2 - command line
#     pip install jupytext notebook
#     jupytext --to notebook eda_kaggle_titanic.py
#     jupyter notebook eda_kaggle_titanic.ipynb      (then: Run All, Save)
#
#   Make the notebook YOURS:
#     * In the notebook, add a Markdown cell (press M on a cell) at the end
#       called "## My 5 observations" and write the 5 observations in your
#       own words, using the numbers printed in step 16.
#     * Add a Markdown cell at the top: dataset name, Kaggle link, your name,
#       date, and the question you are trying to answer.
#
# Checklist for the finished notebook
#   [ ] data loaded, shape and describe() shown
#   [ ] missing values found, cleaned, and the REASON for each choice written
#   [ ] validation cell shows 0 missing values
#   [ ] at least 2 groupby summaries
#   [ ] 2 plots visible inside the notebook, with titles and axis labels
#   [ ] 5 observations, each with a claim, numbers and a source


# =============================================================================
# PRACTICE (try these yourself)
# =============================================================================
# 1. In step 8, fill Age with the overall median instead of the group median.
#    Re-run. Do the survival rates by age group change? Why only a little?
# 2. Make a "FamilySize" column = SibSp + Parch + 1. Use groupby to find the
#    survival rate per family size. Were people travelling alone safer?
# 3. Use groupby on "Embarked". Which port had the highest survival rate?
#    Then check Pclass per port - does class explain the difference?
# 4. Change plot 2 to use ALL ages (df instead of real_age). Find the fake
#    spike the filled ages create.
# 5. Write a 6th observation of your own from exercise 2 or 3, with a claim,
#    numbers and a source. Add it to the observations list and re-run the
#    validation.
# 6. Pick ANOTHER Kaggle CSV (e.g. "Students Performance in Exams") and repeat
#    Parts A-E on it: load, clean, groupby, 2 plots, 5 observations.
