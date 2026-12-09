"""
=============================================================================
 pandas SERIES AND DATAFRAMES - SIMPLE EXAMPLES FOR BEGINNERS
=============================================================================
Setup (once):   pip install pandas
Run:            python pandas_series_dataframes.py

What is pandas?
  * pandas is a Python library for working with TABLES of data
    (like an Excel sheet, but in Python code).
  * It has two main building blocks:
      Series    -> ONE column of data  (a list with labels)
      DataFrame -> a whole TABLE       (many Series side by side)

How to study this file:
  1. Read one section.
  2. Run the file and find that section's output.
  3. Change a value, run again, and see what changes.

Part A  Series
Part B  DataFrames
Part C  Practical exercise: 10 learners (name, marks, attendance)
"""

# "import pandas as pd" loads pandas and gives it the short name "pd".
# Everyone uses "pd", so you will see it in every tutorial.
import pandas as pd


# A small helper that prints a big heading, so the output is easy to read.
def section(title):
    print(f"\n{'=' * 70}\n{title}\n{'=' * 70}")


# #############################################################################
# PART A - SERIES (one column of data)
# #############################################################################
# A Series is like a Python list, but every value also has a LABEL.
# The labels are called the "index".
#
#     index   value
#     -----   -----
#       0      85      <- label 0, value 85
#       1      92
#       2      78


# =============================================================================
# 1. CREATING A SERIES FROM A LIST
# =============================================================================
section("1. Series from a list")

marks = pd.Series([85, 92, 78, 64])     # pd.Series(...) makes a Series

print(marks)
# Output looks like:
#   0    85
#   1    92
#   2    78
#   3    64
#   dtype: int64
#
# Left column  = index (labels). pandas gives 0, 1, 2, 3 automatically.
# Right column = the values.
# dtype        = the type of the values (int64 means whole numbers).


# =============================================================================
# 2. GIVING YOUR OWN LABELS (custom index)
# =============================================================================
section("2. Series with your own labels")

# index=[...] lets you choose the labels instead of 0, 1, 2 ...
marks = pd.Series([85, 92, 78, 64], index=["Asha", "Ravi", "Meera", "John"])
print(marks)
#   Asha     85
#   Ravi     92
#   Meera    78
#   John     64

# You can also make a Series from a dictionary.
# The dictionary KEYS become the labels, the VALUES become the data.
city_population = pd.Series({"Pune": 7.4, "Mumbai": 21.3, "Nagpur": 2.9})
print(city_population)


# =============================================================================
# 3. GETTING VALUES OUT OF A SERIES
# =============================================================================
section("3. Getting values from a Series")

print("Ravi's marks       :", marks["Ravi"])     # by label  -> 92
print("First value        :", marks.iloc[0])     # by position (starts at 0) -> 85
print("Last value         :", marks.iloc[-1])    # -1 means the last one -> 64

# Ask for several labels at once by putting them in a list -> [[ ... ]]
print("Asha and Meera:\n", marks[["Asha", "Meera"]])

# Useful information about the Series
print("All labels (index) :", list(marks.index))
print("All values         :", list(marks.values))
print("How many values    :", len(marks))


# =============================================================================
# 4. MATH AND FILTERING ON A SERIES
# =============================================================================
section("4. Math and filtering on a Series")

# Math works on EVERY value at once - no loop needed.
print("Add 5 grace marks to everyone:\n", marks + 5)

# Ready-made summary functions
print("Total   :", marks.sum())       # 85 + 92 + 78 + 64 = 319
print("Average :", marks.mean())      # 319 / 4 = 79.75
print("Highest :", marks.max())       # 92
print("Lowest  :", marks.min())       # 64
print("Topper  :", marks.idxmax())    # LABEL of the highest value -> Ravi

# Filtering: keep only the values that match a condition.
# Step 1: marks >= 80 gives True/False for each person.
print("Who has 80 or more? (True/False):\n", marks >= 80)
# Step 2: put that inside [ ] to keep only the True ones.
print("Only those with 80 or more:\n", marks[marks >= 80])


# #############################################################################
# PART B - DATAFRAMES (a whole table)
# #############################################################################
# A DataFrame is a table with ROWS and COLUMNS.
# Each column is a Series. All columns share the same row labels (index).
#
#          name    age   city
#     0    Asha     21   Pune       <- row 0
#     1    Ravi     22   Mumbai     <- row 1
#          ^ column  ^ column ^ column


# =============================================================================
# 5. CREATING A DATAFRAME FROM A DICTIONARY
# =============================================================================
section("5. DataFrame from a dictionary")

# The most common way:
#   key   = column name
#   value = a list with that column's data (all lists must be the SAME length)
data = {
    "name": ["Asha", "Ravi", "Meera", "John"],
    "age":  [21, 22, 20, 23],
    "city": ["Pune", "Mumbai", "Nagpur", "Pune"],
}

students = pd.DataFrame(data)     # pd.DataFrame(...) turns it into a table
print(students)
#     name  age    city
# 0   Asha   21    Pune
# 1   Ravi   22  Mumbai
# 2  Meera   20  Nagpur
# 3   John   23    Pune


# =============================================================================
# 6. CREATING A DATAFRAME FROM A LIST OF ROWS
# =============================================================================
section("6. DataFrame from a list of rows")

# Another way: each inner dictionary is ONE row.
# Handy when data comes from JSON or an API (like your week2 lessons).
rows = [
    {"product": "Pen",      "price": 10,  "qty": 5},
    {"product": "Notebook", "price": 45,  "qty": 3},
    {"product": "Bag",      "price": 600, "qty": 1},
]
shop = pd.DataFrame(rows)
print(shop)


# =============================================================================
# 7. LOOKING AT A DATAFRAME (first things to check)
# =============================================================================
section("7. Exploring a DataFrame")

print("shape  (rows, columns):", students.shape)       # (4, 3)
print("column names         :", list(students.columns))
print("row names         :", list(students.index))

print("\nhead(2) -> first 2 rows:\n", students.head(2))
print("\ntail(2) -> last 2 rows:\n", students.tail(2))

print("\ndtypes -> type of each column:")
print(students.dtypes)        # numbers show as int64, text shows as str/object

print("\ninfo() -> short report about the table:")
students.info()               # info() prints by itself, so no print() needed


# =============================================================================
# 8. SELECTING COLUMNS
# =============================================================================
section("8. Selecting columns")

# One column -> use ["column name"]. The result is a Series.
print("Just the names:\n", students["name"])
print("Type:", type(students["name"]))     # pandas Series

# Several columns -> put the names in a LIST, so you need DOUBLE brackets.
# The result is a smaller DataFrame.
print("\nName and city only:\n", students[["name", "city"]])


# =============================================================================
# 9. SELECTING ROWS WITH .loc AND .iloc
# =============================================================================
section("9. Selecting rows: .loc and .iloc")

# .iloc[...] -> by POSITION number  (i = integer position)
# .loc[...]  -> by LABEL            (here the labels happen to be 0, 1, 2, 3)

print("First row (iloc[0]):\n", students.iloc[0])
print("\nRows 0 and 1 (iloc[0:2], 2 is NOT included):\n", students.iloc[0:2])

# .loc[row, column] -> pick one exact cell
print("\nAge in row 1:", students.loc[1, "age"])          # 22

# .loc[rows, [columns]] -> pick some rows AND some columns
print("\nRows 1 to 3, name and age:\n", students.loc[1:3, ["name", "age"]])
# Note: with .loc the end label (3) IS included. With .iloc the end is NOT.


# =============================================================================
# 10. FILTERING ROWS WITH A CONDITION
# =============================================================================
section("10. Filtering rows")

# Same idea as the Series filter: condition gives True/False, then keep True rows.
print("Students from Pune:\n", students[students["city"] == "Pune"])

print("\nStudents older than 21:\n", students[students["age"] > 21])

# Two conditions: use & for AND, | for OR, and put brackets around EACH one.
pune_and_old = students[(students["city"] == "Pune") & (students["age"] > 21)]
print("\nFrom Pune AND older than 21:\n", pune_and_old)


# =============================================================================
# 11. ADDING, CHANGING AND REMOVING COLUMNS
# =============================================================================
section("11. Add / change / remove columns")

# Add a new column: just assign to a new name.
shop["total"] = shop["price"] * shop["qty"]       # calculated for every row
print("Added 'total':\n", shop)

# Add a column with the SAME value for every row
shop["shop_name"] = "City Stores"
print("\nAdded 'shop_name':\n", shop)

# Change one cell with .loc[row, column] = new value
shop.loc[0, "qty"] = 10
print("\nChanged Pen qty to 10:\n", shop)

# Remove a column with drop(columns=[...]). It returns a NEW table.
shop = shop.drop(columns=["shop_name"])
print("\nRemoved 'shop_name':\n", shop)


# =============================================================================
# 12. SORTING
# =============================================================================
section("12. Sorting")

print("By age (small to big):\n", students.sort_values("age"))
print("\nBy age (big to small):\n", students.sort_values("age", ascending=False))


# #############################################################################
# PART C - PRACTICAL EXERCISE
# #############################################################################
# Task:        Create a DataFrame for 10 learners with name, marks, attendance.
# Validation:  Print head(5) and summary statistics with describe().
# Evidence:    The code in this Part C is your DataFrame code snippet.


# =============================================================================
# 13. CREATE THE LEARNERS DATAFRAME
# =============================================================================
section("13. Exercise: DataFrame of 10 learners")

learners_data = {
    "name": ["Asha", "Ravi", "Meera", "John", "Priya",
             "Arjun", "Sneha", "Kiran", "Neha", "Rahul"],
    # marks out of 100
    "marks": [85, 92, 78, 64, 88, 55, 95, 70, 81, 47],
    # attendance as a percentage (out of 100)
    "attendance": [90, 95, 80, 70, 92, 60, 98, 75, 85, 50],
}

learners = pd.DataFrame(learners_data)

print("Full table (10 learners):")
print(learners)
print("Shape:", learners.shape)        # (10, 3) -> 10 rows, 3 columns


# =============================================================================
# 14. VALIDATION: head(5)
# =============================================================================
section("14. Validation: head(5)")

# head(5) shows only the FIRST 5 rows.
# On big tables (thousands of rows) this is how you take a quick look.
print(learners.head(5))


# =============================================================================
# 15. VALIDATION: describe()  (summary statistics)
# =============================================================================
section("15. Validation: describe()")

# describe() calculates statistics for every NUMBER column (marks, attendance).
# The text column "name" is skipped automatically.
print(learners.describe())

# What each row of describe() means:
#   count -> how many values there are (10 learners)
#   mean  -> the average
#   std   -> standard deviation: how spread out the values are
#            (small = everyone is close to the average, big = very different)
#   min   -> the smallest value
#   25%   -> a quarter of the learners are at or below this value
#   50%   -> the MEDIAN: the middle value (half below, half above)
#   75%   -> three quarters of the learners are at or below this value
#   max   -> the biggest value

# .round(2) keeps only 2 decimal places, which is easier to read
print("\nSame, rounded to 2 decimals:")
print(learners.describe().round(2))


# =============================================================================
# 16. BONUS: ANSWER SOME QUESTIONS ABOUT THE LEARNERS
# =============================================================================
section("16. Bonus: questions about the learners")

# Average marks of the class
print("Class average marks :", learners["marks"].mean())

# Who scored the highest? idxmax() gives the ROW label, .loc gets that row.
top_row = learners["marks"].idxmax()
print("Topper              :", learners.loc[top_row, "name"])

# Learners with attendance below 75% (they may need a reminder)
low_attendance = learners[learners["attendance"] < 75]
print("\nAttendance below 75%:\n", low_attendance)

# Add a "result" column: Pass if marks >= 50, otherwise Fail.
# .apply() runs a small function on every value in the column.
# "lambda m: ..." is a tiny one-line function; m is each mark.
learners["result"] = learners["marks"].apply(lambda m: "Pass" if m >= 50 else "Fail")

# Sort by marks, best first, and show the final report
print("\nFinal report (best marks first):")
print(learners.sort_values("marks", ascending=False))

# Count how many passed and failed
print("\nPass / Fail count:")
print(learners["result"].value_counts())


# =============================================================================
# 17. SAVE THE TABLE TO A CSV FILE (opens in Excel)
# =============================================================================
section("17. Save to CSV")

# index=False means "don't write the 0, 1, 2 ... row labels into the file"
learners.to_csv("learners.csv", index=False)
print("Saved learners.csv in the folder you ran this script from")

# Read it back to check it worked
check = pd.read_csv("learners.csv")
print(check.head(3))


# =============================================================================
# PRACTICE (try these yourself)
# =============================================================================
# 1. Make a Series of 5 fruit prices with fruit names as labels.
#    Print the most expensive fruit's name using idxmax().
# 2. In the learners table, print only the "name" and "marks" columns.
# 3. Print learners who have marks above 80 AND attendance above 90.
# 4. Add a column "grade": "A" if marks >= 85, "B" if marks >= 60, else "C".
#    (hint: write a normal def function and use .apply())
# 5. Find the average attendance of learners who passed.
