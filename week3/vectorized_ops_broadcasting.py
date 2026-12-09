"""
=============================================================================
 NumPy VECTORIZED OPERATIONS AND BROADCASTING - SIMPLE EXAMPLES
=============================================================================
Setup (once):   pip install numpy
Run:            python vectorized_ops_broadcasting.py

Part A  Vectorized operations -> do math on a WHOLE array at once (no loops)
Part B  Broadcasting          -> math between arrays of DIFFERENT shapes
Part C  Real-life mini examples + common mistakes

Read the code top to bottom, run it, and compare the printed output with
the comments. Then change the numbers and run it again.
"""

import time

import numpy as np


def section(title):
    print(f"\n{'=' * 70}\n{title}\n{'=' * 70}")


# #############################################################################
# PART A - VECTORIZED OPERATIONS
# #############################################################################
# "Vectorized" means: write the math once, NumPy applies it to every item.
# The loop still happens, but inside NumPy's fast C code, not in Python.


# =============================================================================
# 1. LOOP vs VECTORIZED
# =============================================================================
section("1. Loop vs vectorized")

prices = [100, 200, 300, 400]

# Plain Python: you must loop to add 10 to every price
new_prices = []
for p in prices:
    new_prices.append(p + 10)
print("Python loop :", new_prices)          # [110, 210, 310, 410]

# NumPy: one line, no loop
arr = np.array(prices)
print("NumPy       :", arr + 10)            # [110 210 310 410]

# Careful! The same operator means something different on a Python list
print("list * 2    :", prices * 2)          # list repeated -> [100, 200, 300, 400, 100, ...]
print("array * 2   :", arr * 2)             # each item doubled -> [200 400 600 800]


# =============================================================================
# 2. ARRAY WITH A NUMBER (scalar)
# =============================================================================
section("2. Array (op) number")

a = np.array([1, 2, 3, 4])
print("a + 5   =", a + 5)                   # [6 7 8 9]
print("a - 1   =", a - 1)                   # [0 1 2 3]
print("a * 3   =", a * 3)                   # [ 3  6  9 12]
print("a / 2   =", a / 2)                   # [0.5 1.  1.5 2. ]  (always float)
print("a // 2  =", a // 2)                  # [0 1 1 2]          (floor division)
print("a % 2   =", a % 2)                   # [1 0 1 0]          (remainder)
print("a ** 2  =", a ** 2)                  # [ 1  4  9 16]      (power)


# =============================================================================
# 3. ARRAY WITH ARRAY (same shape -> item by item)
# =============================================================================
section("3. Array (op) array, same shape")

x = np.array([10, 20, 30])
y = np.array([1, 2, 3])
print("x + y =", x + y)                     # [11 22 33]   10+1, 20+2, 30+3
print("x - y =", x - y)                     # [ 9 18 27]
print("x * y =", x * y)                     # [10 40 90]   item by item, NOT matrix multiply
print("x / y =", x / y)                     # [10. 10. 10.]

# Works the same for 2-D arrays
m1 = np.array([[1, 2],
               [3, 4]])
m2 = np.array([[10, 20],
               [30, 40]])
print("m1 + m2 =\n", m1 + m2)               # [[11 22] [33 44]]
print("m1 * m2 =\n", m1 * m2)               # [[ 10  40] [ 90 160]]  item by item
print("m1 @ m2 =\n", m1 @ m2)               # real matrix multiplication (row x column)


# =============================================================================
# 4. COMPARISONS ARE VECTORIZED TOO (give True/False arrays)
# =============================================================================
section("4. Vectorized comparisons")

marks = np.array([35, 80, 55, 92, 28])
print("marks >= 40      :", marks >= 40)    # [False  True  True  True False]
print("passed marks     :", marks[marks >= 40])   # [80 55 92]  (boolean indexing)
print("how many passed  :", np.sum(marks >= 40))  # 3  (True counts as 1)

# Combine conditions with & (and), | (or), ~ (not). Brackets are REQUIRED.
print("between 50 and 90:", marks[(marks >= 50) & (marks <= 90)])   # [80 55]

# np.where(condition, value_if_true, value_if_false) -> vectorized if/else
print("result           :", np.where(marks >= 40, "Pass", "Fail"))


# =============================================================================
# 5. UNIVERSAL FUNCTIONS (ufuncs) - math functions that work on every item
# =============================================================================
section("5. Universal functions (ufuncs)")

n = np.array([1, 4, 9, 16])
print("np.sqrt   :", np.sqrt(n))            # [1. 2. 3. 4.]
print("np.square :", np.square(n))          # [  1  16  81 256]
print("np.abs    :", np.abs(np.array([-3, -1, 2])))      # [3 1 2]
print("np.round  :", np.round(np.array([1.234, 5.678]), 1))  # [1.2 5.7]
print("np.exp    :", np.exp(np.array([0, 1])))           # [1.  2.718...]
print("np.log    :", np.log(np.array([1, np.e])))        # [0. 1.]
print("np.maximum:", np.maximum(np.array([1, 5, 3]), np.array([4, 2, 6])))  # [4 5 6]


# =============================================================================
# 6. WHY BOTHER? A QUICK SPEED TEST
# =============================================================================
section("6. Speed test (1 million numbers)")

big_list = list(range(1_000_000))
big_arr = np.arange(1_000_000)

start = time.perf_counter()
squared_list = [v * v for v in big_list]
loop_time = time.perf_counter() - start

start = time.perf_counter()
squared_arr = big_arr * big_arr
numpy_time = time.perf_counter() - start

print(f"Python loop : {loop_time:.4f} s")
print(f"NumPy       : {numpy_time:.4f} s")
print(f"NumPy is about {loop_time / numpy_time:.0f}x faster here")


# #############################################################################
# PART B - BROADCASTING
# #############################################################################
# Broadcasting = how NumPy does math on arrays with DIFFERENT shapes.
# It "stretches" the smaller array so it matches the bigger one
# (without really copying data in memory).
#
# You already used it: in  a + 5  the single number 5 is stretched to
# [5 5 5 5] so it matches a.


# =============================================================================
# 7. THE BROADCASTING RULES
# =============================================================================
section("7. The rules")

print("""Compare the two shapes from the RIGHT side, one dimension at a time.
Two dimensions fit together if:
   (a) they are equal, OR
   (b) one of them is 1   (that one gets stretched)
If a dimension is missing, treat it as 1.
If any pair breaks both rules -> ValueError.

Examples
   (3, 4) and (4,)    ->  (3, 4) and (1, 4)  ->  result (3, 4)   OK
   (3, 4) and (3, 1)  ->  4 vs 1 ok, 3 vs 3 ok -> result (3, 4)  OK
   (3, 1) and (1, 4)  ->  both stretched       -> result (3, 4)  OK
   (3, 4) and (3,)    ->  4 vs 3  (not equal, neither is 1)      ERROR""")


# =============================================================================
# 8. 2-D ARRAY + 1-D ROW  ->  row is added to EVERY row
# =============================================================================
section("8. Matrix + row")

matrix = np.array([[1, 2, 3],
                   [4, 5, 6]])              # shape (2, 3)
row = np.array([10, 20, 30])                # shape (3,)  -> treated as (1, 3)

print("matrix shape:", matrix.shape, " row shape:", row.shape)
print(matrix + row)
# How NumPy sees it:
#   [[1 2 3]     [[10 20 30]      [[11 22 33]
#    [4 5 6]]  +  [10 20 30]]  =   [14 25 36]]
#                 ^ row copied down


# =============================================================================
# 9. 2-D ARRAY + COLUMN  ->  column is added to EVERY column
# =============================================================================
section("9. Matrix + column")

col = np.array([[100],
                [200]])                     # shape (2, 1)  -> a column

print("matrix shape:", matrix.shape, " col shape:", col.shape)
print(matrix + col)
# How NumPy sees it:
#   [[1 2 3]     [[100 100 100]     [[101 102 103]
#    [4 5 6]]  +  [200 200 200]]  =  [204 205 206]]
#                  ^ column copied across

# Turn a 1-D array into a column with reshape(-1, 1) or [:, np.newaxis]
flat = np.array([100, 200])
print("as column (reshape):\n", flat.reshape(-1, 1))
print("as column (newaxis):\n", flat[:, np.newaxis])


# =============================================================================
# 10. COLUMN + ROW  ->  both stretch, you get a full table
# =============================================================================
section("10. Column + row = table")

c = np.array([[1], [2], [3]])               # shape (3, 1)
r = np.array([10, 20, 30, 40])              # shape (4,)
print(c + r)                                # shape (3, 4)
# [[11 21 31 41]
#  [12 22 32 42]
#  [13 23 33 43]]

# Classic use: a multiplication table in ONE line
nums = np.arange(1, 6)
print("\n5 x 5 multiplication table:")
print(nums.reshape(-1, 1) * nums)


# =============================================================================
# 11. WHEN BROADCASTING FAILS
# =============================================================================
section("11. Shapes that do NOT fit")

m = np.ones((3, 4))                         # shape (3, 4)
bad = np.array([1, 2, 3])                   # shape (3,) -> compared with 4 -> fail

try:
    m + bad
except ValueError as err:
    print("ValueError:", err)

# Fix: if you meant "one value per ROW", make it a column (3, 1)
print("fixed:\n", m + bad.reshape(-1, 1))


# #############################################################################
# PART C - REAL-LIFE MINI EXAMPLES
# #############################################################################


# =============================================================================
# 12. SHOP BILL: quantity x price, plus tax
# =============================================================================
section("12. Shop bill")

items = np.array(["pen", "notebook", "bag"])
qty = np.array([5, 3, 1])
price = np.array([10.0, 45.0, 600.0])

line_total = qty * price                    # vectorized: [ 50. 135. 600.]
with_tax = line_total * 1.18                # broadcasting a scalar (18% GST)

for name, t, wt in zip(items, line_total, with_tax):
    print(f"{name:<10} {t:>8.2f}  -> with tax {wt:>8.2f}")
print(f"{'TOTAL':<10} {line_total.sum():>8.2f}  -> with tax {with_tax.sum():>8.2f}")


# =============================================================================
# 13. STUDENT MARKS: subject-wise average and adding grace marks
# =============================================================================
section("13. Student marks table")

#                   Maths Science English
marks = np.array([[78,    85,     62],      # Asha
                  [90,    72,     88],      # Ravi
                  [55,    60,     70]])     # Meera   -> shape (3, 3)
students = ["Asha", "Ravi", "Meera"]

print("Subject averages:", marks.mean(axis=0))   # down each column
print("Student averages:", marks.mean(axis=1).round(1))  # across each row

# Different grace marks per SUBJECT -> a row, shape (3,)
grace = np.array([5, 0, 3])
print("With subject grace:\n", marks + grace)

# Different bonus per STUDENT -> a column, shape (3, 1)
bonus = np.array([[2], [0], [10]])
print("With student bonus:\n", marks + bonus)

# Cap everything at 100
print("Capped at 100:\n", np.minimum(marks + bonus + grace, 100))


# =============================================================================
# 14. NORMALISING DATA (very common in Machine Learning)
# =============================================================================
section("14. Normalise columns to 0..1")

# Each row = a house, columns = [area in sq ft, bedrooms, age in years]
houses = np.array([[1200, 2, 10],
                   [1800, 3,  5],
                   [ 900, 1, 20],
                   [2400, 4,  2]], dtype=float)

col_min = houses.min(axis=0)                # shape (3,)  one min per column
col_max = houses.max(axis=0)                # shape (3,)

# (4,3) - (3,) and (4,3) / (3,)  -> broadcasting does every column at once
scaled = (houses - col_min) / (col_max - col_min)
print("min per column:", col_min)
print("max per column:", col_max)
print("scaled:\n", scaled.round(2))


# =============================================================================
# 15. DISTANCE FROM ONE POINT TO MANY POINTS
# =============================================================================
section("15. Distance to many points")

shops = np.array([[0, 0],
                  [3, 4],
                  [6, 8],
                  [1, 1]])                  # shape (4, 2)  x, y of each shop
me = np.array([0, 0])                       # shape (2,)

diff = shops - me                           # broadcast: subtract me from every shop
dist = np.sqrt((diff ** 2).sum(axis=1))     # Pythagoras on every row
print("distances:", dist)                   # [ 0.  5. 10.  1.41...]
print("nearest shop index:", dist.argmin()) # 0


# =============================================================================
# 16. COMMON MISTAKES
# =============================================================================
section("16. Common mistakes")

# Mistake 1: using 'and' / 'or' with arrays
v = np.array([1, 5, 10])
try:
    v[(v > 2) and (v < 8)]
except ValueError as err:
    print("Mistake 1 ->", err)
print("Correct   ->", v[(v > 2) & (v < 8)])  # use & and brackets

# Mistake 2: forgetting brackets around each condition
#   v > 2 & v < 8   is read as   v > (2 & v) < 8   -> wrong / error
print("Always write: (v > 2) & (v < 8)")

# Mistake 3: integer arrays stay integers when you assign floats into them
ints = np.array([1, 2, 3])
ints[0] = 9.99
print("Mistake 3 ->", ints, "(9.99 became 9; use dtype=float if needed)")

# Mistake 4: thinking * is matrix multiplication
A = np.array([[1, 2], [3, 4]])
print("Mistake 4 -> A * A =", (A * A).tolist(), "but A @ A =", (A @ A).tolist())

# Mistake 5: shape (3,) is NOT the same as shape (3, 1)
print("Mistake 5 -> (3,) + (3,1) gives shape",
      (np.array([1, 2, 3]) + np.array([[1], [2], [3]])).shape, "not (3,)")


# =============================================================================
# PRACTICE (try these yourself, answers at the very bottom)
# =============================================================================
# 1. Convert temps_c = np.array([0, 25, 37, 100]) to Fahrenheit (F = C*9/5 + 32)
#    without a loop.
# 2. Given  sales = np.array([[10, 20, 30], [40, 50, 60]])  (2 shops x 3 days),
#    subtract each shop's own average from its row.  (hint: keepdims=True)
# 3. Build a 4x4 array where value = row_number + column_number using
#    np.arange and broadcasting.
# 4. Will np.ones((2, 3)) + np.ones((2,)) work? Why / why not?


section("Practice answers")
temps_c = np.array([0, 25, 37, 100])
print("1.", temps_c * 9 / 5 + 32)

sales = np.array([[10, 20, 30], [40, 50, 60]])
print("2.\n", sales - sales.mean(axis=1, keepdims=True))   # (2,3) - (2,1)

idx = np.arange(4)
print("3.\n", idx.reshape(-1, 1) + idx)

print("4. No: compare from the right, 3 vs 2 -> not equal and neither is 1.")
