"""
=============================================================================
 VECTORS AND MATRICES WITH NumPy - SIMPLE EXAMPLES
=============================================================================
Setup (once):   pip install numpy
Run:            python vectors_matrices.py

Why learn vectors and matrices?
  * A VECTOR is just a list of numbers that belong together.
        one learner's marks in 3 subjects  ->  [85, 90, 78]
  * A MATRIX is a table of numbers: rows and columns.
        3 learners x 3 subjects            ->  3 rows, 3 columns
  * Almost all of data science and AI is vectors and matrices:
        a row in a CSV file      = a vector
        a whole table of numbers = a matrix
        an image                 = a matrix of pixel values
        a neural network         = many matrix multiplications
  * NumPy does the maths on the WHOLE vector / matrix at once - no loops.

Part A  Vectors   (create, add, scale, dot product, length)
Part B  Matrices  (create, shape, index, transpose, sums, multiply)
Part C  Practical exercise: 3 learners' marks in a matrix, totals,
        and validation against a manual calculation

Tip: read one section, run the file, find that section's output, then
change something and run it again.
"""

import numpy as np   # "np" is the standard short name everyone uses


# A small helper that prints a big heading, so the output is easy to read.
def section(title):
    print(f"\n{'=' * 70}\n{title}\n{'=' * 70}")


# #############################################################################
# PART A - VECTORS
# #############################################################################


# =============================================================================
# 1. WHAT IS A VECTOR?
# =============================================================================
section("1. What is a vector?")

# A vector = an ordered list of numbers. ORDER MATTERS:
# position 0 = Maths, position 1 = Science, position 2 = English
asha = np.array([85, 90, 78])
print("Asha's marks (Maths, Science, English):", asha)

print("ndim :", asha.ndim)      # 1     -> a vector is a 1-D array
print("shape:", asha.shape)     # (3,)  -> 3 numbers
print("size :", asha.size)      # 3

# Get one value by its position (index starts at 0)
print("Maths  :", asha[0])      # 85
print("English:", asha[-1])     # 78   (-1 = last one)


# =============================================================================
# 2. ADDING AND SUBTRACTING VECTORS
# =============================================================================
section("2. Adding and subtracting vectors")

ravi = np.array([92, 88, 81])
print("Asha:", asha)
print("Ravi:", ravi)

# + and - work POSITION BY POSITION (element-wise):
#   [85, 90, 78] + [92, 88, 81] = [85+92, 90+88, 78+81]
print("Asha + Ravi:", asha + ravi)          # [177 178 159]  marks per subject together
print("Ravi - Asha:", ravi - asha)          # [  7  -2   3]  who is ahead in each subject

# Both vectors MUST have the same length. Try it:
#   asha + np.array([1, 2])   -> ValueError: operands could not be broadcast


# =============================================================================
# 3. MULTIPLYING A VECTOR BY A NUMBER (SCALAR)
# =============================================================================
section("3. Multiplying a vector by a number (scalar)")

# A single number is called a SCALAR. It multiplies EVERY element.
print("Asha's marks         :", asha)
print("Grace marks +5       :", asha + 5)          # [90 95 83]
print("Out of 50 (x 0.5)    :", asha * 0.5)        # [42.5 45.  39. ]
print("As percent of 100 /100:", asha / 100)       # [0.85 0.9  0.78]


# =============================================================================
# 4. SUM, MEAN, MAX OF A VECTOR
# =============================================================================
section("4. Sum, mean, max of a vector")

print("Total  :", asha.sum())          # 85 + 90 + 78 = 253
print("Average:", asha.mean().round(2))  # 253 / 3 = 84.33
print("Best   :", asha.max())          # 90
print("Best subject index:", asha.argmax())   # 1 -> Science (argmax = POSITION of max)


# =============================================================================
# 5. DOT PRODUCT - THE MOST IMPORTANT VECTOR OPERATION
# =============================================================================
section("5. Dot product (weighted total)")

# Dot product = multiply position by position, then ADD everything up.
#   [a, b, c] . [x, y, z] = a*x + b*y + c*z
#
# Real use: a WEIGHTED total. Say Maths counts 50%, Science 30%, English 20%.
weights = np.array([0.5, 0.3, 0.2])

# By hand:  85*0.5 + 90*0.3 + 78*0.2 = 42.5 + 27.0 + 15.6 = 85.1
by_hand = 85 * 0.5 + 90 * 0.3 + 78 * 0.2

print("np.dot(asha, weights):", np.dot(asha, weights))
print("asha @ weights       :", asha @ weights)    # @ means "dot / matrix multiply"
print("by hand              :", round(by_hand, 2))

# Special case: dot with a vector of ONES = a plain total
ones = np.ones(3)
print("asha @ [1, 1, 1]     :", asha @ ones, "(same as asha.sum())")

# Careful: * is NOT the dot product. * only multiplies, it doesn't add up.
print("asha * weights       :", asha * weights, "<- still 3 numbers, not 1")


# =============================================================================
# 6. LENGTH OF A VECTOR AND DISTANCE BETWEEN TWO VECTORS
# =============================================================================
section("6. Length (norm) and distance")

# Think of [3, 4] as an arrow 3 steps right and 4 steps up.
# Its length (Pythagoras) = sqrt(3*3 + 4*4) = sqrt(25) = 5
arrow = np.array([3, 4])
print("Length of [3, 4]:", np.linalg.norm(arrow))     # 5.0

# Distance between two vectors = length of their DIFFERENCE.
# Small distance = similar learners. (This is how "recommendations" work!)
meera = np.array([84, 91, 77])
print("Distance Asha - Meera:", np.linalg.norm(asha - meera).round(2))   # small: similar
print("Distance Asha - Ravi :", np.linalg.norm(asha - ravi).round(2))    # bigger


# #############################################################################
# PART B - MATRICES
# #############################################################################


# =============================================================================
# 7. WHAT IS A MATRIX?
# =============================================================================
section("7. What is a matrix?")

# A matrix = vectors stacked as ROWS. Here: one row per learner.
#                  Maths  Science  English
marks = np.array([[85,    90,      78],     # row 0 = Asha
                  [92,    88,      81],     # row 1 = Ravi
                  [70,    65,      80]])    # row 2 = Meera
print(marks)

print("ndim :", marks.ndim)     # 2       -> a matrix is a 2-D array
print("shape:", marks.shape)    # (3, 3)  -> (rows, columns)  ALWAYS rows first
print("size :", marks.size)     # 9 numbers in total

# Making a matrix from vectors you already have
stacked = np.vstack([asha, ravi])        # vstack = stack vertically (as rows)
print("\nvstack([asha, ravi]):\n", stacked, "\nshape:", stacked.shape)   # (2, 3)


# =============================================================================
# 8. GETTING VALUES, ROWS AND COLUMNS
# =============================================================================
section("8. Indexing: one value, a row, a column")

# marks[row, column]
print("Ravi's Science  marks[1, 1]:", marks[1, 1])     # 88
print("Meera's English marks[2, 2]:", marks[2, 2])     # 80

# : means "all". So marks[1, :] = row 1, all columns
print("Ravi's row      marks[1, :]:", marks[1, :])     # [92 88 81]  (or just marks[1])
print("Maths column    marks[:, 0]:", marks[:, 0])     # [85 92 70]

# A block: rows 0-1, columns 0-1 (end is NOT included, like range)
print("Top-left 2x2    marks[:2, :2]:\n", marks[:2, :2])


# =============================================================================
# 9. TRANSPOSE - SWAP ROWS AND COLUMNS
# =============================================================================
section("9. Transpose (.T)")

# .T flips the matrix: row i becomes column i.
# Before: rows = learners.  After: rows = subjects.
print("marks (learners x subjects):\n", marks)
print("marks.T (subjects x learners):\n", marks.T)

wide = np.array([[1, 2, 3],
                 [4, 5, 6]])
print("\nshape", wide.shape, "-> after .T shape", wide.T.shape)    # (2,3) -> (3,2)


# =============================================================================
# 10. SUMS ALONG AN AXIS - THE KEY TO "TOTALS"
# =============================================================================
section("10. sum(axis=...) - totals per row or per column")

# axis=1 -> add ACROSS each row      -> one total per LEARNER
# axis=0 -> add DOWN each column     -> one total per SUBJECT
#
#                 Maths Science English  | axis=1 (row total)
#     Asha          85     90      78    |  253
#     Ravi          92     88      81    |  261
#     Meera         70     65      80    |  215
#     -----------------------------------
#     axis=0        247    243     239      (column total)
#
# Memory trick: the axis you name is the one that DISAPPEARS.
#   shape (3, 3) -> sum(axis=1) -> shape (3,)  (the columns were added away)

print("Total of everything  marks.sum()      :", marks.sum())          # 729
print("Per learner          marks.sum(axis=1):", marks.sum(axis=1))    # [253 261 215]
print("Per subject          marks.sum(axis=0):", marks.sum(axis=0))    # [247 243 239]
print("Average per subject  marks.mean(axis=0):", marks.mean(axis=0).round(2))


# =============================================================================
# 11. ELEMENT-WISE MATHS ON A MATRIX
# =============================================================================
section("11. Element-wise maths on a matrix")

# Same rules as vectors: a scalar touches EVERY cell
print("Grace marks +2:\n", marks + 2)

# A VECTOR is applied to EVERY ROW ("broadcasting").
# Here each subject gets its own bonus: Maths +0, Science +5, English +2
bonus = np.array([0, 5, 2])
print("\nmarks + [0, 5, 2] (bonus per subject):\n", marks + bonus)

# Comparisons give a True/False matrix - great for counting
print("\nWho scored 80 or more?\n", marks >= 80)
print("How many marks >= 80:", (marks >= 80).sum())      # True counts as 1


# =============================================================================
# 12. MATRIX x VECTOR  (@)  - MANY DOT PRODUCTS AT ONCE
# =============================================================================
section("12. Matrix @ vector")

# matrix @ vector = the dot product of EACH ROW with the vector.
#   row 0 . weights,  row 1 . weights,  row 2 . weights
# So with weights we get every learner's weighted total in ONE line.
print("Weights (Maths 50%, Science 30%, English 20%):", weights)
print("Weighted total per learner:", (marks @ weights).round(2))

# And with a vector of ones -> plain totals (same as sum(axis=1))
print("marks @ [1, 1, 1]         :", marks @ np.ones(3))

# Shape rule: (rows, n) @ (n,) -> (rows,)
#   The "n" in the middle MUST match: 3 subjects in marks, 3 weights.


# =============================================================================
# 13. MATRIX x MATRIX  (@)
# =============================================================================
section("13. Matrix @ matrix")

# Each cell of the result = dot product of (a row of A) and (a column of B).
# Shape rule: (r, n) @ (n, c) -> (r, c)       inner numbers must match!
#
# Example: two different weighting schemes, one per COLUMN of W.
#   column 0 = "Science stream" weights, column 1 = "Arts stream" weights
W = np.array([[0.4, 0.2],     # Maths
              [0.4, 0.2],     # Science
              [0.2, 0.6]])    # English
print("marks shape", marks.shape, "@ W shape", W.shape)
result = marks @ W
print("Result shape:", result.shape)       # (3, 2): 3 learners x 2 schemes
print(result.round(1))
print("-> row = learner, column 0 = Science-stream score, column 1 = Arts-stream score")

# * vs @ - the most common beginner mistake
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
print("\nA * B (cell by cell):\n", A * B)     # [[ 5 12] [21 32]]
print("A @ B (matrix multiply):\n", A @ B)    # [[19 22] [43 50]]
#   A @ B top-left = row 0 of A . column 0 of B = 1*5 + 2*7 = 19


# =============================================================================
# 14. THE IDENTITY MATRIX
# =============================================================================
section("14. Identity matrix (the '1' of matrices)")

# 1s on the diagonal, 0s everywhere else.
# Any matrix @ identity = the same matrix (like any number x 1 = same number)
I = np.eye(3, dtype=int)
print(I)
print("marks @ I equals marks?", np.array_equal(marks @ I, marks))    # True


# #############################################################################
# PART C - PRACTICAL EXERCISE
#   Represent 3 learners' marks in a NumPy matrix and calculate totals.
#   Validation rule: totals must match a manual calculation.
# #############################################################################


# =============================================================================
# 15. THE MARKS MATRIX
# =============================================================================
section("15. Exercise: the marks matrix")

learners = ["Asha", "Ravi", "Meera"]
subjects = ["Maths", "Science", "English", "Computer"]

# 3 learners (rows) x 4 subjects (columns)
marks_matrix = np.array([
    [85, 90, 78, 88],     # Asha
    [92, 88, 81, 95],     # Ravi
    [70, 65, 80, 72],     # Meera
])

print("Shape:", marks_matrix.shape, "->", marks_matrix.shape[0], "learners x",
      marks_matrix.shape[1], "subjects")

# Print it as a neat table with names
print(f"\n{'':8}" + "".join(f"{s:>10}" for s in subjects))
for name, row in zip(learners, marks_matrix):
    print(f"{name:8}" + "".join(f"{m:>10}" for m in row))


# =============================================================================
# 16. TOTALS WITH NumPy (3 DIFFERENT WAYS)
# =============================================================================
section("16. Exercise: totals with NumPy")

# Way 1: sum across each row
totals_sum = marks_matrix.sum(axis=1)

# Way 2: matrix @ vector of ones (the linear-algebra way)
totals_dot = marks_matrix @ np.ones(marks_matrix.shape[1], dtype=int)

# Way 3: np.sum function (same as way 1, just written differently)
totals_np = np.sum(marks_matrix, axis=1)

print("sum(axis=1)    :", totals_sum)
print("matrix @ ones  :", totals_dot)
print("np.sum(axis=1) :", totals_np)

# Extra results that come straight from the totals
max_total = 100 * marks_matrix.shape[1]                  # 4 subjects x 100 = 400
percent = (totals_sum / max_total * 100).round(2)
subject_totals = marks_matrix.sum(axis=0)
topper = learners[totals_sum.argmax()]

print(f"\n{'Learner':8}{'Total':>8}{'Percent':>10}")
for name, total, pct in zip(learners, totals_sum, percent):
    print(f"{name:8}{total:>8}{pct:>9}%")

print("\nSubject totals:", dict(zip(subjects, subject_totals.tolist())))
print("Class grand total:", marks_matrix.sum())
print("Topper:", topper)


# =============================================================================
# 17. MANUAL CALCULATION (NO NumPy)
# =============================================================================
section("17. Exercise: manual calculation")

# (a) Written by hand, exactly as you would on paper:
#     Asha  : 85 + 90 + 78 + 88 = 341
#     Ravi  : 92 + 88 + 81 + 95 = 356
#     Meera : 70 + 65 + 80 + 72 = 287
#
# (True story: the first version of this file said 343 for Asha - a slip
#  in mental adding. The validation in step 18 caught it straight away.
#  That is exactly WHY we compare against a manual calculation.)
hand_totals = [341, 356, 287]
print("Totals worked out on paper:", hand_totals)

# (b) Plain Python loops - adding one number at a time, no NumPy at all
loop_totals = []
for row in marks_matrix.tolist():          # .tolist() -> ordinary Python lists
    total = 0
    for mark in row:
        total = total + mark
    loop_totals.append(total)
print("Totals with plain loops   :", loop_totals)

# Show the working for each learner, so anyone can check it
for name, row, total in zip(learners, marks_matrix.tolist(), loop_totals):
    print(f"  {name:6}: {' + '.join(str(m) for m in row)} = {total}")


# =============================================================================
# 18. VALIDATION - NumPy TOTALS MUST MATCH THE MANUAL TOTALS
# =============================================================================
section("18. Validation: NumPy totals == manual totals")

# array_equal -> True only if both have the same shape AND the same values
check_hand = np.array_equal(totals_sum, hand_totals)
check_loop = np.array_equal(totals_sum, loop_totals)
check_ways = np.array_equal(totals_sum, totals_dot) and np.array_equal(totals_sum, totals_np)

print(f"{'Learner':8}{'NumPy':>8}{'By hand':>9}{'Loop':>7}  Match?")
for i, name in enumerate(learners):
    ok = totals_sum[i] == hand_totals[i] == loop_totals[i]
    print(f"{name:8}{totals_sum[i]:>8}{hand_totals[i]:>9}{loop_totals[i]:>7}  {'YES' if ok else 'NO'}")

print("\nNumPy == paper totals      :", check_hand)
print("NumPy == loop totals       :", check_loop)
print("All 3 NumPy ways agree     :", check_ways)

# assert stops the program with an error if the condition is False.
# If you see the PASSED line, the validation rule is satisfied.
assert check_hand, "NumPy totals do NOT match the paper calculation!"
assert check_loop, "NumPy totals do NOT match the loop calculation!"
assert check_ways, "The NumPy methods disagree with each other!"
# The grand total must be the same whether you add rows first or columns first
assert totals_sum.sum() == subject_totals.sum() == marks_matrix.sum()

print("\nVALIDATION PASSED: totals match the manual calculation")


# =============================================================================
# PRACTICE (try these yourself)
# =============================================================================
# 1. Change Meera's Maths mark from 70 to 75. Run the file. Which check fails,
#    and why? Fix hand_totals so it passes again.
# 2. Add a 4th learner (a new ROW). What is the new shape? Update learners and
#    hand_totals too.
# 3. Add a 5th subject (a new COLUMN) using np.hstack or np.column_stack.
#    hint: np.column_stack([marks_matrix, [75, 80, 68]])
# 4. Use weights [0.3, 0.3, 0.2, 0.2] and marks_matrix @ weights to get a
#    weighted score per learner. Check Asha's by hand.
# 5. Find each learner's BEST subject with marks_matrix.argmax(axis=1) and
#    print the subject NAME, not the number.
# 6. Which two learners are most similar? Use np.linalg.norm on the
#    difference of their rows (see step 6).
