"""
=============================================================================
 pandas: CLEANING DATA, MISSING VALUES AND GROUPBY - SIMPLE EXAMPLES
=============================================================================
Setup (once):   pip install pandas
Run:            python data_cleaning_groupby.py

Why clean data?
  Real data is almost never perfect. You will often see:
    * extra spaces            " Asha"   instead of "Asha"
    * different spellings     "10-a", "10A", "10 a"  for the SAME class
    * missing values          an empty cell where marks should be
    * wrong types             marks stored as text "85" instead of number 85
    * duplicate rows          the same learner entered twice
  If you calculate averages on messy data, the answers will be WRONG.
  So the usual order is:   CLEAN  ->  CHECK  ->  ANALYSE

Part A  Cleaning text, types and duplicates
Part B  Missing values (NaN)
Part C  groupby (calculate per group, e.g. average per class)
Part D  Practical exercise: the full data cleaning script

Tip: read one section, run the file, find that section's output, then
change something and run it again.
"""

# pandas for tables, numpy only for np.nan (the "missing value" marker)
import numpy as np
import pandas as pd


# A small helper that prints a big heading, so the output is easy to read.
def section(title):
    print(f"\n{'=' * 70}\n{title}\n{'=' * 70}")


# #############################################################################
# PART A - CLEANING TEXT, TYPES AND DUPLICATES
# #############################################################################


# =============================================================================
# 1. CLEANING TEXT WITH .str
# =============================================================================
section("1. Cleaning text with .str")

# A column of names typed by different people - spaces and capitals are a mess
names = pd.Series(["  asha", "RAVI ", "meera", " John "])
print("Before:", list(names))

# .str gives you Python's string tools for EVERY value in the column at once.
print("strip()  :", list(names.str.strip()))           # remove spaces at both ends
print("lower()  :", list(names.str.lower()))           # all small letters
print("upper()  :", list(names.str.upper()))           # ALL CAPITAL LETTERS
print("title()  :", list(names.str.title()))           # First Letter Capital

# You can chain them: first strip, then title
clean_names = names.str.strip().str.title()
print("strip + title:", list(clean_names))             # ['Asha', 'Ravi', 'Meera', 'John']


# =============================================================================
# 2. FIXING CATEGORY NAMES (same thing, different spellings)
# =============================================================================
section("2. Fixing category names")

# These are all the SAME class, but pandas thinks they are 5 different ones
classes = pd.Series(["10-A", "10a", " 10 A", "10A", "10 a "])
print("Before:", list(classes))
print("Unique values before:", classes.nunique())       # 5  (wrong!)

# Step by step:
#   strip()           -> remove spaces at the ends   " 10 A" -> "10 A"
#   upper()           -> same capital letters        "10a"   -> "10A"
#   replace("-", "")  -> remove dashes               "10-A"  -> "10A"
#   replace(" ", "")  -> remove spaces in between    "10 A"  -> "10A"
fixed = (
    classes.str.strip()
    .str.upper()
    .str.replace("-", "")
    .str.replace(" ", "")
)
print("After :", list(fixed))
print("Unique values after:", fixed.nunique())          # 1  (correct!)

# Another way: map each wrong spelling to the right one with a dictionary.
# Useful when spellings are completely different words.
subjects = pd.Series(["Maths", "math", "Mathematics", "Sci", "Science"])
fix_map = {"math": "Maths", "Mathematics": "Maths", "Sci": "Science"}
print("\nreplace with a dictionary:", list(subjects.replace(fix_map)))


# =============================================================================
# 3. FIXING WRONG TYPES (numbers stored as text)
# =============================================================================
section("3. Text to numbers with pd.to_numeric")

# Marks came from a form, so they are TEXT. One person typed "absent".
marks_text = pd.Series(["85", "92", "absent", "64"])
print("Before:", list(marks_text), "| dtype:", marks_text.dtype)

# You cannot do math on text:   "85" + "92" = "8592"  (joins the text!)
# pd.to_numeric turns text into numbers.
# errors="coerce" means: if something can't become a number (like "absent"),
# put NaN (missing) there instead of crashing.
marks_num = pd.to_numeric(marks_text, errors="coerce")
print("After :", list(marks_num), "| dtype:", marks_num.dtype)
# "absent" became nan -> we will learn how to handle that in Part B


# =============================================================================
# 4. REMOVING DUPLICATE ROWS
# =============================================================================
section("4. Removing duplicates")

df = pd.DataFrame({
    "name":  ["Asha", "Ravi", "Asha", "Meera"],
    "marks": [85, 92, 85, 78],
})
print("Before:\n", df)

# duplicated() -> True for a row that is an exact copy of an EARLIER row
print("\nIs duplicate?", list(df.duplicated()))        # [False, False, True, False]

# drop_duplicates() -> keeps the first copy, removes the rest
df = df.drop_duplicates()
print("\nAfter drop_duplicates():\n", df)

# Notice the row labels are now 0, 1, 3 (2 was removed).
# reset_index(drop=True) renumbers them 0, 1, 2 again.
df = df.reset_index(drop=True)
print("\nAfter reset_index(drop=True):\n", df)


# =============================================================================
# 5. RENAMING COLUMNS
# =============================================================================
section("5. Renaming columns")

df = pd.DataFrame({" Student Name ": ["Asha"], "MARKS": [85]})
print("Before:", list(df.columns))

# Rename one by one with a dictionary {old_name: new_name}
df = df.rename(columns={" Student Name ": "name", "MARKS": "marks"})
print("After :", list(df.columns))

# Or clean ALL column names in one go (strip spaces + small letters)
df2 = pd.DataFrame({" Name ": ["Ravi"], "Class ": ["10A"]})
df2.columns = df2.columns.str.strip().str.lower()
print("Cleaned all columns:", list(df2.columns))


# #############################################################################
# PART B - MISSING VALUES (NaN)
# #############################################################################
# In pandas a missing value is shown as NaN ("Not a Number").
# It comes from empty cells, None in Python, or failed conversions (Part A.3).
#
# IMPORTANT: NaN is not 0. 0 means "scored zero"; NaN means "we don't know".


# =============================================================================
# 6. FINDING MISSING VALUES
# =============================================================================
section("6. Finding missing values")

df = pd.DataFrame({
    "name":       ["Asha", "Ravi", "Meera", "John", "Priya"],
    "marks":      [85, np.nan, 78, None, 88],     # np.nan and None both = missing
    "attendance": [90, 95, np.nan, 70, 92],
})
print(df)

# isna() -> True where a value is missing
print("\nisna():\n", df.isna())

# isna().sum() -> COUNT of missing values in each column  (most useful!)
# (True counts as 1, False as 0, so sum() counts the Trues)
print("\nMissing per column:\n", df.isna().sum())

# Total missing in the whole table
print("\nTotal missing:", df.isna().sum().sum())          # 3

# Show only the rows where marks are missing
print("\nRows with missing marks:\n", df[df["marks"].isna()])

# notna() is the opposite: True where a value EXISTS
print("\nRows with marks present:\n", df[df["marks"].notna()])


# =============================================================================
# 7. OPTION 1 - REMOVE MISSING VALUES with dropna()
# =============================================================================
section("7. dropna() - remove rows with missing values")

# dropna() removes every row that has ANY missing value
print("dropna():\n", df.dropna())                         # only 3 rows left

# subset=[...] -> only look at certain columns
print("\ndropna(subset=['marks']):\n", df.dropna(subset=["marks"]))

# Careful: dropping rows means LOSING learners from your report.
# Use it only when the row is useless without that value.


# =============================================================================
# 8. OPTION 2 - FILL MISSING VALUES with fillna()
# =============================================================================
section("8. fillna() - fill in missing values")

# Fill with a fixed number
print("fillna(0) on marks:", list(df["marks"].fillna(0)))

# Fill with the column AVERAGE (mean) - a common choice for numbers
avg = df["marks"].mean()            # mean() skips NaN automatically
print("Mean of known marks:", avg)   # (85 + 78 + 88) / 3 = 83.67
print("fillna(mean):", list(df["marks"].fillna(avg).round(1)))

# Fill with the MEDIAN (middle value) - better when there are extreme values
print("fillna(median):", list(df["marks"].fillna(df["marks"].median())))

# Fill a text column with a word
cities = pd.Series(["Pune", None, "Mumbai"])
print("Text fillna:", list(cities.fillna("Unknown")))

# To SAVE the change, assign the result back to the column:
df["marks"] = df["marks"].fillna(avg)
df["attendance"] = df["attendance"].fillna(df["attendance"].mean())
print("\nTable after filling:\n", df.round(1))
print("Missing now:", df.isna().sum().sum())              # 0


# #############################################################################
# PART C - GROUPBY (calculations per group)
# #############################################################################
# groupby works in 3 steps:  SPLIT -> APPLY -> COMBINE
#
#   class  marks                 SPLIT by class        APPLY mean   COMBINE
#   10A     80        10A: 80, 90        ->   85   \
#   10B     70   ->   10B: 70, 60        ->   65    >  10A 85
#   10A     90                                     /   10B 65
#   10B     60


# =============================================================================
# 9. BASIC GROUPBY
# =============================================================================
section("9. groupby basics")

df = pd.DataFrame({
    "name":   ["Asha", "Ravi", "Meera", "John", "Priya", "Arjun"],
    "class":  ["10A", "10B", "10A", "10B", "10C", "10C"],
    "gender": ["F", "M", "F", "M", "F", "M"],
    "marks":  [80, 70, 90, 60, 75, 85],
})
print(df)

# Read this as: "group by class, take the marks column, find the mean"
print("\nAverage marks per class:\n", df.groupby("class")["marks"].mean())

# Other calculations work the same way
print("\nTotal marks per class:\n", df.groupby("class")["marks"].sum())
print("\nHighest marks per class:\n", df.groupby("class")["marks"].max())

# How many learners in each class?
print("\nLearners per class:\n", df.groupby("class").size())


# =============================================================================
# 10. SEVERAL CALCULATIONS AT ONCE with agg()
# =============================================================================
section("10. agg() - many results in one table")

summary = df.groupby("class")["marks"].agg(["count", "mean", "min", "max"])
print(summary)

# Give the result columns your own names: new_name=("column", "calculation")
summary2 = df.groupby("class").agg(
    learners=("name", "count"),
    average=("marks", "mean"),
    best=("marks", "max"),
)
print("\nWith custom names:\n", summary2)


# =============================================================================
# 11. GROUP BY TWO COLUMNS, SORT, AND reset_index()
# =============================================================================
section("11. Two columns, sorting, reset_index")

# Average marks for each class AND gender combination
print(df.groupby(["class", "gender"])["marks"].mean())

# Sort groups from best to worst average
class_avg = df.groupby("class")["marks"].mean().sort_values(ascending=False)
print("\nBest class first:\n", class_avg)

# The group names become the INDEX (row labels).
# reset_index() turns them back into a normal column -> a normal table.
print("\nAs a normal table:\n", class_avg.reset_index())


# =============================================================================
# 12. transform() - put the group result back on EVERY row
# =============================================================================
section("12. transform() - group value on every row")

# mean()      -> ONE value per group      (3 rows: 10A, 10B, 10C)
# transform() -> the group value for EACH learner (6 rows, same as df)
df["class_avg"] = df.groupby("class")["marks"].transform("mean")
df["above_class_avg"] = df["marks"] > df["class_avg"]
print(df)
# This is very useful for filling missing values with the CLASS average
# (we do exactly that in the exercise below).


# #############################################################################
# PART D - PRACTICAL EXERCISE: DATA CLEANING SCRIPT
# #############################################################################
# Task:        Handle missing marks, fix category (class) names,
#              calculate average by class.
# Validation:  No null/missing marks remain after cleaning.
# Evidence:    Sections 13-19 below are your data cleaning script.


# =============================================================================
# 13. STEP 0 - THE MESSY (RAW) DATA
# =============================================================================
section("13. Exercise: the messy raw data")

raw_data = {
    "name": ["  asha", "Ravi ", "MEERA", "john", "Priya", "arjun",
             "Sneha", "kiran ", "Neha", "Rahul", "ravi"],
    # Same 3 classes (10A, 10B, 10C) typed in many different ways
    "class": ["10-A", "10a", " 10 A", "10B", "10-b", "10 B ",
              "10c", "10C", "10-C", "10A", "10 a"],
    # Marks as TEXT, with missing values (None) and one "absent"
    "marks": ["85", "92", None, "64", "absent", "55",
              "95", None, "81", "47", "92"],
    "attendance": [90, 95, 80, 70, 92, 60, 98, 75, 85, 50, 95],
}
learners = pd.DataFrame(raw_data)

print(learners)
print("\nClass names before:", sorted(learners["class"].unique()))
print("Missing marks before:", learners["marks"].isna().sum())
# Problems we can see:
#   * names have spaces and mixed capitals
#   * the class column has 11 spellings for only 3 classes
#   * marks are text, 2 are missing, and one says "absent"
#   * the last row "ravi" is the same learner as row 1 "Ravi "


# =============================================================================
# 14. STEP 1 - CLEAN THE NAMES
# =============================================================================
section("14. Step 1: clean names")

learners["name"] = learners["name"].str.strip().str.title()
print(list(learners["name"]))


# =============================================================================
# 15. STEP 2 - FIX THE CLASS (CATEGORY) NAMES
# =============================================================================
section("15. Step 2: fix class names")

learners["class"] = (
    learners["class"].str.strip()       # remove spaces at the ends
    .str.upper()                        # 10a -> 10A
    .str.replace("-", "")               # 10-A -> 10A
    .str.replace(" ", "")               # 10 A -> 10A
)
print("Class names after:", sorted(learners["class"].unique()))   # ['10A', '10B', '10C']


# =============================================================================
# 16. STEP 3 - MARKS: TEXT TO NUMBERS
# =============================================================================
section("16. Step 3: marks text -> numbers")

# "absent" can't become a number, so coerce turns it into NaN (missing)
learners["marks"] = pd.to_numeric(learners["marks"], errors="coerce")
print("dtype now:", learners["marks"].dtype)
print("Missing marks now:", learners["marks"].isna().sum())       # 3 (2 None + 1 absent)


# =============================================================================
# 17. STEP 4 - REMOVE DUPLICATE LEARNERS
# =============================================================================
section("17. Step 4: remove duplicates")

# Only NOW can we see the duplicate: "Ravi " and "ravi" both became "Ravi".
# That's why we clean text BEFORE removing duplicates.
print("Duplicate rows found:", learners.duplicated().sum())        # 1
learners = learners.drop_duplicates().reset_index(drop=True)
print("Learners left:", len(learners))                             # 10


# =============================================================================
# 18. STEP 5 - HANDLE MISSING MARKS
# =============================================================================
section("18. Step 5: fill missing marks with the CLASS average")

print("Learners with missing marks:\n", learners[learners["marks"].isna()])

# Why class average and not 0?
#   0 would unfairly pull the class average down.
#   The class average is a fair guess for a learner in that class.
class_average = learners.groupby("class")["marks"].transform("mean")
learners["marks"] = learners["marks"].fillna(class_average).round(1)

# (A simpler choice would be the whole-school average:
#   learners["marks"] = learners["marks"].fillna(learners["marks"].mean()) )

print("\nCleaned table:\n", learners)


# =============================================================================
# 19. VALIDATION - NO MISSING MARKS MAY REMAIN
# =============================================================================
section("19. Validation: no missing marks")

missing_after = learners["marks"].isna().sum()
print("Missing marks after cleaning:", missing_after)

# assert stops the program with an error if the condition is False.
# If you see the PASSED line, the rule is satisfied.
assert missing_after == 0, "There are still missing marks!"
print("VALIDATION PASSED: no null/missing marks remain")

# Extra checks a careful cleaner would do
print("Class names are clean:", sorted(learners["class"].unique()) == ["10A", "10B", "10C"])
print("No duplicate rows    :", learners.duplicated().sum() == 0)


# =============================================================================
# 20. RESULT - AVERAGE MARKS BY CLASS
# =============================================================================
section("20. Result: average marks by class")

class_report = (
    learners.groupby("class")
    .agg(
        learners=("name", "count"),
        avg_marks=("marks", "mean"),
        avg_attendance=("attendance", "mean"),
    )
    .round(1)
    .reset_index()
)
print(class_report)

best = class_report.loc[class_report["avg_marks"].idxmax(), "class"]
print("\nBest class by average marks:", best)

# Save the cleaned data so you can open it in Excel
learners.to_csv("learners_cleaned.csv", index=False)
print("Saved learners_cleaned.csv")


# =============================================================================
# PRACTICE (try these yourself)
# =============================================================================
# 1. Make a Series ["  pune", "PUNE ", "Pune", "mumbai"] and clean it so there
#    are only 2 unique cities. Print .nunique() to check.
# 2. In the raw data, change "absent" to "0". How does the 10B average change?
#    Is 0 a fair value for an absent learner?
# 3. Instead of the class average, fill missing marks with the class MEDIAN.
#    (hint: transform("median"))
# 4. Use groupby to find the HIGHEST attendance in each class.
# 5. Add a "result" column (Pass if marks >= 50) and count passes per class
#    with  learners.groupby("class")["result"].value_counts()
