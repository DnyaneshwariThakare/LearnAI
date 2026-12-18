"""
=============================================================================
 MATRIX MULTIPLICATION AND TRANSFORMATIONS - SIMPLE EXAMPLES
=============================================================================
Setup (once):   pip install numpy matplotlib
Run:            python matrix_multiplication_transformations.py

What you already know (vectors_matrices.py):
  * A matrix is a table of numbers: shape = (rows, columns)
  * The dot product: multiply position by position, then add up
  * @ is matrix multiplication,  * is cell-by-cell multiplication

What this file adds:
  * HOW matrix multiplication works, cell by cell
  * The SHAPE RULE: which matrices can be multiplied, and what shape comes out
  * Transformations: a 2x2 matrix can scale, rotate, flip or slant a shape.
    This is how computer graphics, games and image tools move things around,
    and it is what every layer of a neural network does to its input.

Part A  How matrix multiplication works
Part B  The shape rule
Part C  Transformations (scale, rotate, reflect, shear, combining)
Part D  Practical exercise: 2x3 @ 3x2, explain the output shape,
        validate that the shape is (2, 2)

Notebook-ready:
  Every "# %%" line starts a CELL. In VS Code you will see "Run Cell" above
  each one. To save the notebook (the EVIDENCE TO SAVE):
    Ctrl+Shift+P -> "Jupyter: Export Current Python File as Jupyter Notebook"
    -> save as matrix_multiplication_transformations.ipynb -> Run All -> Save
"""

# %%
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

# True  -> show each chart in a window (close it to continue)
# False -> only save the PNG files, no windows
SHOW_PLOTS = True

# Inside Jupyter there is no __file__, so fall back to the current folder
try:
    HERE = Path(__file__).parent
except NameError:
    HERE = Path.cwd()

PLOTS_DIR = HERE / "plots"
PLOTS_DIR.mkdir(exist_ok=True)


# A small helper that prints a big heading, so the output is easy to read.
def section(title):
    print(f"\n{'=' * 70}\n{title}\n{'=' * 70}")


# #############################################################################
# PART A - HOW MATRIX MULTIPLICATION WORKS
# #############################################################################


# %%
# =============================================================================
# 1. ONE CELL = ONE DOT PRODUCT (ROW OF A . COLUMN OF B)
# =============================================================================
section("1. One cell = row of A . column of B")

A = np.array([[1, 2],
              [3, 4]])
B = np.array([[5, 6],
              [7, 8]])

# To get the cell in ROW i, COLUMN j of the answer:
#   take ROW i of A, take COLUMN j of B, do the dot product.
#
#   A = | 1  2 |     B = | 5  6 |
#       | 3  4 |         | 7  8 |
#
#   top-left     = row 0 of A . col 0 of B = 1*5 + 2*7 = 19
#   top-right    = row 0 of A . col 1 of B = 1*6 + 2*8 = 22
#   bottom-left  = row 1 of A . col 0 of B = 3*5 + 4*7 = 43
#   bottom-right = row 1 of A . col 1 of B = 3*6 + 4*8 = 50

print("A @ B =\n", A @ B)             # [[19 22] [43 50]]

# Check one cell yourself in code:
print("row 0 of A:", A[0, :], "  col 0 of B:", B[:, 0])
print("their dot product:", A[0, :] @ B[:, 0])     # 19


# %%
# =============================================================================
# 2. THE SAME THING WITH PLAIN LOOPS (TO SEE EVERY STEP)
# =============================================================================
section("2. Matrix multiplication with plain loops")


def matmul_by_hand(X, Y):
    """Multiply two matrices with loops only - shows exactly what @ does."""
    rows, inner = X.shape
    inner_y, cols = Y.shape
    assert inner == inner_y, f"Can't multiply {X.shape} by {Y.shape}"

    result = np.zeros((rows, cols), dtype=X.dtype)
    for i in range(rows):                   # every row of X
        for j in range(cols):               # every column of Y
            total = 0
            for k in range(inner):          # walk along the row / down the column
                total += X[i, k] * Y[k, j]
            result[i, j] = total
    return result


print("By loops:\n", matmul_by_hand(A, B))
print("Same as A @ B?", np.array_equal(matmul_by_hand(A, B), A @ B))   # True


# %%
# =============================================================================
# 3. ORDER MATTERS: A @ B IS USUALLY NOT B @ A
# =============================================================================
section("3. Order matters")

# With normal numbers 3 * 5 == 5 * 3. With matrices that is usually FALSE.
print("A @ B =\n", A @ B)
print("B @ A =\n", B @ A)             # [[23 34] [31 46]] - different!
print("Equal?", np.array_equal(A @ B, B @ A))


# %%
# =============================================================================
# 4. THREE WAYS TO WRITE IT (AND ONE WRONG WAY)
# =============================================================================
section("4. @ vs np.matmul vs np.dot vs *")

print("A @ B          :\n", A @ B)                # use this one
print("np.matmul(A, B):\n", np.matmul(A, B))      # same
print("np.dot(A, B)   :\n", np.dot(A, B))         # same for 2-D matrices
print("A * B  (WRONG - cell by cell, not matrix multiplication):\n", A * B)


# #############################################################################
# PART B - THE SHAPE RULE
# #############################################################################


# %%
# =============================================================================
# 5. THE SHAPE RULE: (r, n) @ (n, c) -> (r, c)
# =============================================================================
section("5. The shape rule")

# Write the two shapes next to each other:
#
#      (2, 3)  @  (3, 4)
#          ^       ^
#          +-------+   the INNER numbers must be EQUAL  (3 == 3)  -> allowed
#
#      (2, 3)  @  (3, 4)  ->  (2, 4)
#       ^              ^
#       +--------------+   the OUTER numbers give the RESULT shape
#
# Why? Each cell is (row of A) . (column of B).
#   * A row of A has 3 numbers, a column of B has 3 numbers -> dot works.
#   * A has 2 rows    -> the answer has 2 rows.
#   * B has 4 columns -> the answer has 4 columns.

rng = np.random.default_rng(0)
examples = [((2, 3), (3, 4)), ((4, 2), (2, 4)), ((1, 5), (5, 1)), ((5, 1), (1, 5))]
for shape_a, shape_b in examples:
    X = rng.integers(0, 5, size=shape_a)
    Y = rng.integers(0, 5, size=shape_b)
    print(f"{str(shape_a):8} @ {str(shape_b):8} -> {(X @ Y).shape}")

# Notice the last two: (1,5) @ (5,1) is ONE number, (5,1) @ (1,5) is a 5x5 table!


# %%
# =============================================================================
# 6. WHEN THE SHAPES DON'T FIT
# =============================================================================
section("6. When the inner numbers don't match")

X = np.ones((2, 3))
Y = np.ones((2, 3))
try:
    X @ Y                     # (2, 3) @ (2, 3): inner numbers are 3 and 2
except ValueError as error:
    print("Error:", error)

# A common fix: transpose one of them so the inner numbers match
print("X @ Y.T works:", (X @ Y.T).shape)      # (2, 3) @ (3, 2) -> (2, 2)


# #############################################################################
# PART C - TRANSFORMATIONS
# #############################################################################
#
# A point on paper is a vector [x, y].
# Multiplying it by a 2x2 matrix MOVES the point to a new place.
# Do it to every corner of a shape and the whole shape changes.
#
# Trick: put all the points in ONE matrix, one point per COLUMN.
#   shape (2, n_points). Then  M @ points  moves ALL of them at once:
#   (2, 2) @ (2, n) -> (2, n)


# %%
# =============================================================================
# 7. A SHAPE AS A MATRIX OF POINTS
# =============================================================================
section("7. A shape as a matrix of points")

# A house shape: each COLUMN is one corner [x, y]. The last point repeats the
# first so the drawing closes up.
house = np.array([
    [0, 2, 2, 1, 0, 0],      # x values
    [0, 0, 2, 3, 2, 0],      # y values
])
print("house shape:", house.shape, "-> 2 coordinates x", house.shape[1], "points")


def draw(ax, points, title, color):
    """Draw the original house (grey) and a transformed one (color)."""
    ax.plot(house[0], house[1], color="#bbbbbb", linestyle="--", label="original")
    ax.fill(points[0], points[1], color=color, alpha=0.35)
    ax.plot(points[0], points[1], color=color, label="transformed")
    ax.set_title(title, fontsize=10)
    ax.set_xlim(-5, 5)
    ax.set_ylim(-5, 5)
    ax.set_aspect("equal")
    ax.axhline(0, color="black", linewidth=0.5)
    ax.axvline(0, color="black", linewidth=0.5)
    ax.grid(alpha=0.3)


# %%
# =============================================================================
# 8. THE BASIC TRANSFORMATIONS
# =============================================================================
section("8. Scale, rotate, reflect, shear")

# Identity: changes nothing (the "1" of matrices)
identity = np.array([[1, 0],
                     [0, 1]])

# Scale: x times 1.5, y times 0.5  -> wider and flatter
scale = np.array([[1.5, 0],
                  [0,   0.5]])

# Rotate by an angle (counter-clockwise). 90 degrees here.
angle = np.radians(90)
rotate = np.array([[np.cos(angle), -np.sin(angle)],
                   [np.sin(angle),  np.cos(angle)]])

# Reflect across the y-axis (mirror): x becomes -x, y stays
reflect = np.array([[-1, 0],
                    [ 0, 1]])

# Shear: slants the shape. New x = x + 1*y, y stays.
shear = np.array([[1, 1],
                  [0, 1]])

transforms = {
    "identity": identity,
    "scale (1.5, 0.5)": scale,
    "rotate 90 degrees": rotate,
    "reflect (mirror)": reflect,
    "shear": shear,
}

# What each one does to the single point [2, 1]
point = np.array([2, 1])
for name, M in transforms.items():
    print(f"{name:18} [2, 1] -> {np.round(M @ point, 2)}")

# Easy way to READ a transformation matrix:
#   column 0 = where the point [1, 0] goes
#   column 1 = where the point [0, 1] goes
print("\nRotate: [1,0] goes to", np.round(rotate[:, 0], 2),
      " and [0,1] goes to", np.round(rotate[:, 1], 2))

# Draw all of them
fig, axes = plt.subplots(1, 5, figsize=(16, 3.6))
colors = ["#555555", "#3b7dd8", "#e76f51", "#2a9d8f", "#9b5de5"]
for ax, (name, M), color in zip(axes, transforms.items(), colors):
    draw(ax, M @ house, name, color)     # (2, 2) @ (2, 6) -> (2, 6)
axes[0].legend(loc="lower left", fontsize=8)
plt.tight_layout()
path = PLOTS_DIR / "transformations.png"
plt.savefig(path, dpi=100, bbox_inches="tight")
print("\nSaved:", path)
if SHOW_PLOTS:
    plt.show()
plt.close()


# %%
# =============================================================================
# 9. COMBINING TRANSFORMATIONS = MULTIPLYING THEIR MATRICES
# =============================================================================
section("9. Combining transformations")

# "First scale, then rotate" = rotate @ (scale @ house)
#                            = (rotate @ scale) @ house
# So two moves become ONE matrix. Read it RIGHT TO LEFT: scale happens first.
combined = rotate @ scale
step_by_step = rotate @ (scale @ house)
in_one_go = combined @ house

print("rotate @ scale =\n", np.round(combined, 2))
print("Same result both ways?", np.allclose(step_by_step, in_one_go))   # True

# And order matters here too (section 3): rotate-then-shear is NOT
# shear-then-rotate. Try it:
print("shear @ rotate == rotate @ shear?",
      np.allclose(shear @ rotate, rotate @ shear))       # False

fig, axes = plt.subplots(1, 2, figsize=(7, 3.6))
draw(axes[0], (shear @ rotate) @ house, "rotate first, then shear", "#e76f51")
draw(axes[1], (rotate @ shear) @ house, "shear first, then rotate", "#3b7dd8")
plt.tight_layout()
path = PLOTS_DIR / "combined_order_matters.png"
plt.savefig(path, dpi=100, bbox_inches="tight")
print("Saved:", path)
if SHOW_PLOTS:
    plt.show()
plt.close()


# #############################################################################
# PART D - PRACTICAL EXERCISE
#   Multiply a 2x3 matrix by a 3x2 matrix and explain the output shape.
#   Validation rule: the output matrix has shape (2, 2).
# #############################################################################


# %%
# =============================================================================
# 10. THE TWO MATRICES (A REAL-LIFE MEANING)
# =============================================================================
section("10. Exercise: a 2x3 matrix and a 3x2 matrix")

# M (2x3): how many of each item 2 learners bought
#                 pens  notebooks  bags
M = np.array([[    3,        2,      1],      # Asha
              [    5,        0,      2]])     # Ravi

# N (3x2): price of each item in 2 different shops
#                 Shop A  Shop B
N = np.array([[     10,     12],      # pen
              [     40,     35],      # notebook
              [    300,    280]])     # bag

print("M (learners x items), shape", M.shape, ":\n", M)
print("N (items x shops),    shape", N.shape, ":\n", N)


# %%
# =============================================================================
# 11. MULTIPLY THEM
# =============================================================================
section("11. Exercise: M @ N")

result = M @ N
print("M @ N =\n", result)
print("Shape:", result.shape)

# Meaning of each cell: what each learner would pay in each shop
learners = ["Asha", "Ravi"]
shops = ["Shop A", "Shop B"]
print(f"\n{'':6}" + "".join(f"{s:>9}" for s in shops))
for name, row in zip(learners, result):
    print(f"{name:6}" + "".join(f"{v:>9}" for v in row))


# %%
# =============================================================================
# 12. EXPLAIN THE OUTPUT SHAPE
# =============================================================================
section("12. Exercise: why is the answer 2x2?")

explanation = f"""
  M has shape {M.shape}  ->  2 rows (learners), 3 columns (items)
  N has shape {N.shape}  ->  3 rows (items),    2 columns (shops)

      ({M.shape[0]}, {M.shape[1]})  @  ({N.shape[0]}, {N.shape[1]})
           ^       ^
           +-------+   inner numbers are equal (3 == 3), so we CAN multiply.
                       Each learner's row has 3 numbers and each shop's
                       column has 3 numbers, so every dot product fits.
                       The 3 "items" are used up by the adding - they vanish.

      ({M.shape[0]}, {M.shape[1]})  @  ({N.shape[0]}, {N.shape[1]})  ->  ({M.shape[0]}, {N.shape[1]})
       ^                 ^
       +-----------------+   outer numbers give the result shape:
                             2 rows    = one per learner (from M)
                             2 columns = one per shop    (from N)

  So the result is 2 x 2 = 4 cells, and each cell is one dot product.
"""
print(explanation)

# The reverse order is ALSO allowed here, but gives a totally different shape:
print("N @ M has shape", (N @ M).shape, "- (3, 2) @ (2, 3) -> (3, 3)")
print("(It has no sensible meaning here: 'items x items' - order matters!)")


# %%
# =============================================================================
# 13. CHECK EVERY CELL BY HAND
# =============================================================================
section("13. Exercise: check every cell by hand")

# Asha, Shop A: 3*10 + 2*40 + 1*300 = 30 + 80 + 300  = 410
# Asha, Shop B: 3*12 + 2*35 + 1*280 = 36 + 70 + 280  = 386
# Ravi, Shop A: 5*10 + 0*40 + 2*300 = 50 +  0 + 600  = 650
# Ravi, Shop B: 5*12 + 0*35 + 2*280 = 60 +  0 + 560  = 620
by_hand = np.array([[410, 386],
                    [650, 620]])
print("Worked out on paper:\n", by_hand)

# Show the working for every cell, built from the data itself
for i, name in enumerate(learners):
    for j, shop in enumerate(shops):
        terms = " + ".join(f"{M[i, k]}*{N[k, j]}" for k in range(M.shape[1]))
        print(f"  {name}, {shop}: {terms} = {result[i, j]}")


# %%
# =============================================================================
# 14. VALIDATION - THE OUTPUT MUST HAVE SHAPE (2, 2)
# =============================================================================
section("14. Validation: output shape is (2, 2)")

print("Shape of M @ N:", result.shape)
print("Equal to paper answer:", np.array_equal(result, by_hand))
print("Equal to loop answer :", np.array_equal(result, matmul_by_hand(M, N)))

# assert stops the program with an error if the condition is False.
assert M.shape == (2, 3), "M must be 2x3"
assert N.shape == (3, 2), "N must be 3x2"
assert result.shape == (2, 2), f"Expected (2, 2) but got {result.shape}"
assert np.array_equal(result, by_hand), "@ does not match the paper calculation!"
assert np.array_equal(result, matmul_by_hand(M, N)), "@ does not match the loops!"

print("\nVALIDATION PASSED: (2, 3) @ (3, 2) -> (2, 2), and every value checks out")


# =============================================================================
# PRACTICE (try these yourself)
# =============================================================================
# 1. Add a 3rd learner (a new ROW in M). Before running, PREDICT the shape of
#    M @ N. Then run and check. Update by_hand and the validation.
# 2. Add a 3rd shop (a new COLUMN in N). Predict the new shape again.
# 3. Try M @ M. Why does it fail? Which single change (hint: .T) makes it work,
#    and what shape comes out?
# 4. Change the rotation angle in section 8 to 45 degrees. Where does the
#    point [2, 0] go? Check it: it should be about [1.41, 1.41].
# 5. Make a matrix that makes the house twice as big. Then one that flips it
#    upside down (hint: mirror across the x-axis -> y becomes -y).
# 6. Rotate by 90 degrees FOUR times: rotate @ rotate @ rotate @ rotate.
#    What matrix do you get? Why does that make sense?
