"""
=============================================================================
 NumPy ARRAYS AND INDEXING - SIMPLE EXAMPLES
=============================================================================
Setup (once):   pip install numpy
Run:            python numpy_arrays_indexing.py

Why NumPy?
  * A NumPy array (ndarray) holds items of ONE type in a compact block of
    memory, so it is much faster and smaller than a Python list.
  * Math works on the whole array at once (no loops needed).
"""

import numpy as np   # "np" is the standard short name everyone uses


def section(title):
    print(f"\n{'=' * 70}\n{title}\n{'=' * 70}")


# =============================================================================
# 1. CREATING ARRAYS
# =============================================================================
section("1. Creating arrays")

a = np.array([10, 20, 30, 40, 50])        # from a Python list  (1-D array)
print(a)                                   # [10 20 30 40 50]  (no commas!)
print(type(a))                             # <class 'numpy.ndarray'>

m = np.array([[1, 2, 3],
              [4, 5, 6]])                  # list of lists -> 2-D array (matrix)
print(m)

print(np.zeros(3))                         # [0. 0. 0.]            all zeros
print(np.ones((2, 3)))                     # 2 rows x 3 columns of ones
print(np.full((2, 2), 7))                  # filled with one value
print(np.eye(3, dtype=int))                # identity matrix
print(np.arange(0, 10, 2))                 # [0 2 4 6 8]  like range(), but an array
print(np.linspace(0, 1, 5))                # 5 evenly spaced numbers from 0 to 1
print(np.random.default_rng(42).integers(1, 10, size=5))   # 5 random ints (1..9)


# =============================================================================
# 2. ARRAY ATTRIBUTES: shape, ndim, size, dtype
# =============================================================================
section("2. Attributes")

print(m.shape)       # (2, 3) -> 2 rows, 3 columns
print(m.ndim)        # 2      -> number of dimensions (axes)
print(m.size)        # 6      -> total number of items
print(m.dtype)       # int64  -> data type of each item (int32 on some systems)

f = np.array([1, 2, 3], dtype=float)       # choose a data type yourself
print(f, f.dtype)                          # [1. 2. 3.] float64
print(np.array([1, 2.5, 3]).dtype)         # float64 -> mixed values are upcast
print(a.astype(float))                     # convert to another type (returns a copy)


# =============================================================================
# 3. INDEXING A 1-D ARRAY  (starts at 0, just like lists)
# =============================================================================
section("3. 1-D indexing")

#   index:       0   1   2   3   4
#   a      = [  10  20  30  40  50 ]
#   negative:   -5  -4  -3  -2  -1

print(a[0])          # 10   first item
print(a[2])          # 30
print(a[-1])         # 50   last item
print(a[-2])         # 40   second from the end

a2 = a.copy()
a2[1] = 99           # change an item by index
print(a2)            # [10 99 30 40 50]
print (a)


# =============================================================================
# 4. SLICING  array[start:stop:step]   (stop is NOT included)
# =============================================================================
section("4. Slicing")

print(a[1:4])        # [20 30 40]   items 1, 2, 3
print(a[:3])         # [10 20 30]   from the beginning
print(a[2:])         # [30 40 50]   to the end
print(a[::2])        # [10 30 50]   every 2nd item
print(a[::-1])       # [50 40 30 20 10]   reversed
print(a[-3:])        # [30 40 50]   last three

# !! IMPORTANT: a slice is a VIEW, not a copy. It shares memory with the original.
b = np.array([1, 2, 3, 4, 5])
view = b[1:4]
view[0] = 100        # changing the slice...
print(b)             # [  1 100   3   4   5]  ...changes the original too!

safe = b[1:4].copy() # use .copy() when you want an independent array
safe[0] = -1
print(b)             # unchanged by safe


# =============================================================================
# 5. INDEXING A 2-D ARRAY  array[row, column]
# =============================================================================
section("5. 2-D indexing")

grid = np.array([[1, 2, 3, 4],
                 [5, 6, 7, 8],
                 [9, 10, 11, 12]])         # 3 rows x 4 columns

print(grid[0, 0])        # 1     row 0, column 0
print(grid[1, 2])        # 7     row 1, column 2
print(grid[-1, -1])      # 12    last row, last column
print(grid[1][2])        # 7     also works, but grid[1, 2] is faster and preferred

print(grid[0])           # [1 2 3 4]    whole first row
print(grid[:, 0])        # [1 5 9]      whole first column (":" means "all rows")
print(grid[1, :])        # [5 6 7 8]    whole second row
print(grid[0:2, 1:3])    # [[2 3] [6 7]]   rows 0-1, columns 1-2 (a sub-grid)
print(grid[::2, ::2])    # [[ 1  3] [ 9 11]]   every other row and column

grid2 = grid.copy()
grid2[1, 1] = 0          # change one cell
grid2[:, 3] = -1         # set a whole column
grid2[0] = 100           # set a whole row
print(grid2)


# =============================================================================
# 6. BOOLEAN INDEXING (filter with a condition)
# =============================================================================
section("6. Boolean indexing")

scores = np.array([45, 82, 67, 90, 33, 78])

mask = scores > 60                  # a True/False array, one value per item
print(mask)                         # [False  True  True  True False  True]
print(scores[mask])                 # [82 67 90 78]    keep only True positions
print(scores[scores > 60])          # same thing in one line
print(scores[(scores > 40) & (scores < 80)])   # AND  -> use &  with parentheses
print(scores[(scores < 40) | (scores > 85)])   # OR   -> use |
print(scores[~(scores > 60)])       # NOT  -> use ~

scores_copy = scores.copy()
scores_copy[scores_copy < 40] = 40  # replace values by condition
print(scores_copy)                  # [45 82 67 90 40 78]

print((scores > 60).sum())          # 4 -> how many items match (True counts as 1)
print(np.where(scores > 60)[0])     # [1 2 3 5] -> POSITIONS where the condition is True
print(np.where(scores >= 50, "pass", "fail"))   # choose a value per item


# =============================================================================
# 7. FANCY INDEXING (index with a list of positions)
# =============================================================================
section("7. Fancy indexing")

print(a[[0, 2, 4]])           # [10 30 50]  pick items 0, 2 and 4
print(a[[4, 0, 4]])           # [50 10 50]  any order, repeats allowed
print(grid[[0, 2]])           # rows 0 and 2
print(grid[:, [0, 3]])        # columns 0 and 3
print(grid[[0, 1, 2], [1, 2, 3]])   # [ 2  7 12] -> pairs (0,1), (1,2), (2,3)
# Unlike slices, fancy indexing and boolean indexing return a COPY.


# =============================================================================
# 8. MATH ON WHOLE ARRAYS (vectorised, no loops)
# =============================================================================
section("8. Vectorised math")

x = np.array([1, 2, 3])
y = np.array([10, 20, 30])

print(x + y)          # [11 22 33]    item by item
print(x * y)          # [10 40 90]    NOT a dot product, just item-wise
print(x * 2)          # [2 4 6]       a single number applies to every item
print(x ** 2)         # [1 4 9]
print(np.sqrt(y))     # [3.16 4.47 5.48]
print(x @ y)          # 140 = 1*10 + 2*20 + 3*30   (dot product)

# Compare with a Python list, where * repeats and + joins:
print([1, 2, 3] * 2)           # [1, 2, 3, 1, 2, 3]
print([1, 2, 3] + [10, 20, 30])   # [1, 2, 3, 10, 20, 30]

# Broadcasting: NumPy stretches smaller arrays to fit bigger ones.
print(grid + np.array([100, 200, 300, 400]))   # adds the row to EVERY row of grid
print(grid + np.array([[1], [2], [3]]))        # adds 1 to row 0, 2 to row 1, 3 to row 2


# =============================================================================
# 9. SUMMARY FUNCTIONS (aggregations)
# =============================================================================
section("9. Aggregations")

print(scores.sum(), scores.mean(), scores.min(), scores.max())   # 395 65.83 33 90
print(scores.argmax(), scores.argmin())   # 3 4 -> POSITION of the max / min
print(np.sort(scores))                    # sorted copy
print(np.std(scores).round(2))            # standard deviation

# axis: 0 = down the rows (one result per column), 1 = across (one per row)
print(grid.sum())              # 78            everything
print(grid.sum(axis=0))        # [15 18 21 24] column totals
print(grid.sum(axis=1))        # [10 26 42]    row totals
print(grid.mean(axis=1))       # [ 2.5  6.5 10.5]


# =============================================================================
# 10. RESHAPING AND JOINING
# =============================================================================
section("10. Reshape, flatten, stack")

r = np.arange(12)
print(r.reshape(3, 4))         # 12 items -> 3 rows x 4 columns
print(r.reshape(2, -1))        # -1 means "work this number out for me" -> (2, 6)
print(grid.flatten())          # back to 1-D (copy)
print(grid.T)                  # transpose: rows become columns, shape (4, 3)

print(np.concatenate([x, y]))              # [ 1  2  3 10 20 30]
print(np.vstack([x, y]))                   # stack as rows    -> 2 x 3
print(np.hstack([x, y]))                   # side by side     -> 1-D of length 6


# =============================================================================
# 11. COMMON MISTAKES
# =============================================================================
section("11. Common mistakes")

try:
    print(a[10])                           # index out of range
except IndexError as e:
    print("IndexError:", e)

try:
    print(np.array([1, 2, 3]) + np.array([1, 2]))   # shapes cannot be matched
except ValueError as e:
    print("ValueError:", e)

try:
    print(scores[(scores > 40) and (scores < 80)])   # "and" does not work on arrays
except ValueError as e:
    print("ValueError: use & and | instead of 'and' / 'or'")

print(np.array([1, 2, 3]) == np.array([1, 2, 3]))        # [ True  True  True ]
print(np.array_equal(np.array([1, 2, 3]), np.array([1, 2, 3])))   # True -> one answer


# =============================================================================
# 12. MINI EXAMPLE: STUDENT MARKS
# =============================================================================
section("12. Mini example")

# rows = students, columns = subjects (maths, science, english)
marks = np.array([[90, 85, 70],
                  [60, 75, 80],
                  [40, 55, 65],
                  [88, 92, 95]])
names = np.array(["Asha", "Ravi", "Meena", "Kiran"])

print("average per student:", marks.mean(axis=1))      # one value per row
print("average per subject:", marks.mean(axis=0))      # one value per column
print("best in maths      :", names[marks[:, 0].argmax()])     # Asha
print("scored 80+ in science:", names[marks[:, 1] >= 80])      # ['Asha' 'Kiran']
passed_all = names[(marks >= 50).all(axis=1)]                  # every subject >= 50
print("passed all subjects:", passed_all)                      # all but Meena

marks[marks < 50] += 10                # give grace marks to anything below 50
print(marks)


# =============================================================================
# QUICK REFERENCE
# =============================================================================
print("""
QUICK REFERENCE
 np.array(list)         create            a.shape / a.ndim / a.size / a.dtype
 a[i]  a[i, j]          single item       a[start:stop:step]   slice (a VIEW)
 a[:, j]  a[i, :]       column / row      a[mask]  a[[1, 3]]   copies
 &  |  ~                AND / OR / NOT on masks (not and / or / not)
 a.sum(axis=0 or 1)     0 = per column, 1 = per row
 a.reshape(r, c)        change shape      a.copy()             independent copy
""")
