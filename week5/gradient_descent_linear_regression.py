"""
=============================================================================
 GRADIENT DESCENT IN PRACTICE - LINEAR REGRESSION FROM SCRATCH
=============================================================================
Setup (once):   pip install numpy matplotlib
Run:            python gradient_descent_linear_regression.py

The big idea in one picture
  You are standing on a hill in thick fog and want to reach the bottom.
  You can't see the valley, but you CAN feel which way the ground slopes
  under your feet. So you take a small step DOWNHILL. Then feel again.
  Step again. Repeat until the ground is flat.

  That is gradient descent:
    * the HILL        = the loss (how wrong the model is)
    * where you STAND = the model's parameters (w and b)
    * the SLOPE       = the gradient (calculated with a derivative)
    * the STEP SIZE   = the learning rate

  Linear regression is a simple example of supervised machine learning.
  Each training example gives the model one input (hours studied) and a
  known answer (marks). The model predicts marks, measures its mistakes,
  and adjusts its weight and bias to reduce those mistakes.
  Neural networks often use the same basic training loop with many more
  parameters and a different prediction task.

Study link
  https://developers.google.com/machine-learning/crash-course/linear-regression/gradient-descent

Part A  Gradient descent on a simple curve (one number to find)
Part B  The learning rate: too small, just right, too big
Part C  Practical exercise: linear regression y = w*x + b from scratch
        (no scikit-learn), printing parameters and loss every 100 steps
Part D  Check the answer and plot it

Notebook-ready: every "# %%" line starts a cell ("Run Cell" in VS Code).
"""

# %%
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

# True  -> show each chart in a window (close it to continue)
# False -> only save the PNG files, no windows
SHOW_PLOTS = False

try:
    HERE = Path(__file__).parent
except NameError:            # inside Jupyter there is no __file__
    HERE = Path.cwd()

PLOTS_DIR = HERE / "plots"
PLOTS_DIR.mkdir(exist_ok=True)


def section(title):
    print(f"\n{'=' * 70}\n{title}\n{'=' * 70}")


def save_and_show(filename):
    """Save the current chart to the plots folder, then show it (optional)."""
    path = PLOTS_DIR / filename
    plt.tight_layout()
    plt.savefig(path, dpi=100, bbox_inches="tight")
    print("Saved:", path)
    if SHOW_PLOTS:
        plt.show()
    plt.close()


# #############################################################################
# PART A - GRADIENT DESCENT ON A SIMPLE CURVE
# #############################################################################


# %%
# =============================================================================
# 1. A LOSS WITH ONE PARAMETER
# =============================================================================
section("1. A loss with one parameter")

# Pretend the loss is   L(w) = (w - 3)^2
# It is a U-shaped curve. The lowest point is at w = 3 (loss 0).
# We KNOW the answer is 3 - so we can check that gradient descent finds it.


def loss_1d(w):
    return (w - 3) ** 2


# The SLOPE (derivative) of (w - 3)^2 is 2 * (w - 3).
#   w = 0  -> slope = -6   (negative: the curve goes DOWN to the right -> move right)
#   w = 5  -> slope = +4   (positive: the curve goes UP to the right   -> move left)
#   w = 3  -> slope =  0   (flat: we are at the bottom)
def slope_1d(w):
    return 2 * (w - 3)


for w in [0, 5, 3]:
    print(f"w = {w}:  loss = {loss_1d(w):>2}   slope = {slope_1d(w):>3}")


# %%
# =============================================================================
# 2. THE UPDATE RULE:  w = w - learning_rate * slope
# =============================================================================
section("2. The update rule, step by step")

# Why MINUS? The slope points UPHILL. We want to go DOWNHILL, the opposite way.
#   slope negative -> w - (negative) -> w gets bigger -> moves right
#   slope positive -> w - (positive) -> w gets smaller -> moves left
#
# The learning rate (lr) controls how big each step is.

w = 0.0                  # start anywhere - a bad guess is fine
lr = 0.1

print(f"{'step':>4} {'w':>8} {'slope':>8} {'loss':>8}")
for step in range(11):
    print(f"{step:>4} {w:>8.4f} {slope_1d(w):>8.4f} {loss_1d(w):>8.4f}")
    w = w - lr * slope_1d(w)           # <- THE whole algorithm is this line

# Notice: big steps at first (the slope is steep), then smaller and smaller
# steps as the curve flattens near the bottom. Nobody told it to slow down!


# #############################################################################
# PART B - THE LEARNING RATE
# #############################################################################


# %%
# =============================================================================
# 3. TOO SMALL, JUST RIGHT, TOO BIG
# =============================================================================
section("3. The learning rate: too small, just right, too big")


def run_1d(lr, steps=20, start=0.0):
    """Run gradient descent on loss_1d and return every w visited."""
    w = start
    path = [w]
    for _ in range(steps):
        w = w - lr * slope_1d(w)
        path.append(w)
    return np.array(path)


rates = {"too small (0.01)": 0.01, "just right (0.1)": 0.1,
         "big, zig-zags (0.95)": 0.95, "too big (1.1)": 1.1}
paths = {name: run_1d(lr) for name, lr in rates.items()}

for name, path in paths.items():
    print(f"{name:22} after 20 steps: w = {path[-1]:>9.3f}   loss = {loss_1d(path[-1]):>10.3f}")

# too small -> still far from 3: it works, but slowly
# just right -> very close to 3
# 0.95      -> jumps over the bottom to the other side each time, and only
#              slowly gets closer (w ends up on the wrong side of 3)
# too big   -> each jump lands HIGHER than the last: it runs away ("diverges")

fig, axes = plt.subplots(1, 4, figsize=(16, 3.6))
curve_w = np.linspace(-4, 10, 200)
for ax, (name, path) in zip(axes, paths.items()):
    ax.plot(curve_w, loss_1d(curve_w), color="#bbbbbb")
    shown = path[:8]
    ax.plot(shown, loss_1d(shown), "o-", color="#e76f51", markersize=4)
    ax.set_title(name, fontsize=10)
    ax.set_xlabel("w")
    ax.set_ylim(-2, 50)
    ax.grid(alpha=0.3)
axes[0].set_ylabel("loss")
save_and_show("gd_learning_rates.png")


# #############################################################################
# PART C - PRACTICAL EXERCISE: LINEAR REGRESSION FROM SCRATCH
# #############################################################################


# %%
# =============================================================================
# 4. THE DATA: HOURS STUDIED -> MARKS
# =============================================================================
section("4. The data: hours studied -> marks")

# We MAKE the data, so we know the true answer and can check our model.
# True rule: marks = 5 * hours + 40, plus some random noise (real life is messy)
TRUE_W, TRUE_B = 5.0, 40.0

rng = np.random.default_rng(42)           # fixed seed -> same data every run
hours = rng.uniform(1, 10, size=50)       # 50 learners, 1 to 10 hours
marks = TRUE_W * hours + TRUE_B + rng.normal(0, 3, size=50)

print("First 5 learners:")
for h, m in zip(hours[:5], marks[:5]):
    print(f"  studied {h:4.1f} hours -> {m:5.1f} marks")
print("Number of learners:", len(hours))


# %%
# =============================================================================
# 5. THE MODEL AND THE LOSS
# =============================================================================
section("5. The model and the loss (MSE)")

# MODEL: a straight line with 2 parameters
#   prediction = w * x + b
#     w = slope      (extra marks per extra hour)
#     b = intercept  (marks with 0 hours)


def predict(x, w, b):
    return w * x + b


# LOSS: Mean Squared Error (MSE)
#   error = prediction - true value
#   MSE   = average of error^2
# Squaring keeps errors from canceling out and gives big misses more weight.
# If the model predicts 68 and 76 for actual marks of 70 and 80, the
# errors are -2 and -4. The loss is (4 + 16) / 2 = 10.


def mse(y_pred, y_true):
    return np.mean((y_pred - y_true) ** 2)


# A random guess is very wrong:
print("Guess w=0, b=0  -> MSE =", round(mse(predict(hours, 0, 0), marks), 2))
print("Guess w=3, b=30 -> MSE =", round(mse(predict(hours, 3, 30), marks), 2))
print("True  w=5, b=40 -> MSE =", round(mse(predict(hours, 5, 40), marks), 2),
      "(not 0 because of the noise)")


# %%
# =============================================================================
# 6. THE GRADIENTS (WHICH WAY IS DOWNHILL FOR w AND FOR b?)
# =============================================================================
section("6. The gradients")

# Now the loss depends on TWO numbers, so we need TWO slopes:
#   how does the loss change if I nudge w?   -> dL/dw
#   how does the loss change if I nudge b?   -> dL/db
#
# For MSE with prediction = w*x + b, the calculus gives:
#   error = prediction - y
#   dL/dw = 2 * mean(error * x)
#   dL/db = 2 * mean(error)
#
# Intuition:
#   * If predictions are too HIGH, error is positive -> dL/db positive
#     -> b goes DOWN. Makes sense.
#   * For w the error is multiplied by x: learners with many hours have a
#     big say in the slope, which makes sense too.


def gradients(x, y, w, b):
    error = predict(x, w, b) - y
    dw = 2 * np.mean(error * x)
    db = 2 * np.mean(error)
    return dw, db


dw, db = gradients(hours, marks, 0, 0)
print(f"At w=0, b=0:  dL/dw = {dw:.2f}   dL/db = {db:.2f}")
print("Both negative -> increase w and b (go right on both hills).")

# Check the calculus with a "numerical slope": nudge w a tiny bit and see
# how much the loss changes. If both agree, the formula is right.
tiny = 1e-6
numeric_dw = (mse(predict(hours, tiny, 0), marks) - mse(predict(hours, -tiny, 0), marks)) / (2 * tiny)
print(f"Numerical check of dL/dw: {numeric_dw:.2f}  (should match {dw:.2f})")


# %%
# =============================================================================
# 7. THE TRAINING LOOP  (VALIDATION RULE: PRINT EVERY 100 STEPS)
# =============================================================================
section("7. Training: gradient descent on w and b")

LEARNING_RATE = 0.02
STEPS = 2000
PRINT_EVERY = 100


def train(x, y, lr, steps, print_every):
    """Fit y = w*x + b with gradient descent. Returns w, b and the history."""
    w, b = 0.0, 0.0
    history = []

    print(f"{'step':>5} {'weight (w)':>12} {'bias (b)':>12} {'loss (MSE)':>12}")
    # Step 0 is the starting guess. Step 100 means 100 updates are complete.
    for step in range(steps + 1):
        if step % print_every == 0:
            loss = mse(predict(x, w, b), y)
            print(f"{step:>5} {w:>12.4f} {b:>12.4f} {loss:>12.4f}")
            history.append((step, w, b, loss))

        if step == steps:
            break

        # Use all training examples to find how the loss changes with w and b.
        dw, db = gradients(x, y, w, b)
        # Subtract each gradient times the learning rate to go downhill.
        w = w - lr * dw
        b = b - lr * db

    return w, b, history


w, b, history = train(hours, marks, LEARNING_RATE, STEPS, PRINT_EVERY)

# How to read the table:
#   * loss drops FAST in the first 100 steps, then slowly - like the 1-D example
#   * w shoots up quickly, then slowly comes back DOWN while b climbs.
#     Early on, w does all the work (it has the bigger gradient, because hours
#     multiply it). Then b catches up and w can relax to its real value.


# %%
# =============================================================================
# 8. VALIDATION - THE LOG REALLY HAS EVERY 100th STEP, AND LOSS WENT DOWN
# =============================================================================
section("8. Validation")

logged_steps = [h[0] for h in history]
losses = [h[3] for h in history]

print("Steps printed:", logged_steps)

assert logged_steps == list(range(0, STEPS + 1, PRINT_EVERY)), "Missing a 100-step report!"
assert all(later <= earlier for earlier, later in zip(losses, losses[1:])), "Loss went UP!"
assert losses[-1] < losses[0] / 100, "Loss did not drop enough - train longer?"

print(f"Loss: {losses[0]:.2f} at the start -> {losses[-1]:.2f} at the end")
print("VALIDATION PASSED: parameters and loss printed every 100 steps, loss kept falling")


# #############################################################################
# PART D - CHECK THE ANSWER AND PLOT IT
# #############################################################################


# %%
# =============================================================================
# 9. DID WE FIND THE RIGHT LINE?
# =============================================================================
section("9. Compare with the exact answer")

# For a straight line there is also an EXACT formula ("least squares").
# np.polyfit uses it. It is NOT scikit-learn - just a check for our answer.
exact_w, exact_b = np.polyfit(hours, marks, deg=1)

print(f"{'':22}{'w':>8}{'b':>9}")
print(f"{'gradient descent':22}{w:>8.3f}{b:>9.3f}")
print(f"{'exact (np.polyfit)':22}{exact_w:>8.3f}{exact_b:>9.3f}")
print(f"{'true rule we used':22}{TRUE_W:>8.3f}{TRUE_B:>9.3f}")

assert abs(w - exact_w) < 0.01 and abs(b - exact_b) < 0.05, "GD did not reach the exact answer"
print("\nGradient descent matches the exact answer.")
print("(It is not exactly 5 and 40 because of the random noise in the data.)")

# Use the model
for h in [2, 6, 9]:
    print(f"Prediction: {h} hours of study -> {predict(h, w, b):.1f} marks")


# For many AI models, solving for the best parameters directly is impractical.
# Gradient-based optimizers improve the parameters one update at a time.


# %%
# =============================================================================
# 10. PLOTS: THE LOSS CURVE AND THE FITTED LINE
# =============================================================================
section("10. Plots: loss curve and fitted line")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.5))

# Left: loss every 100 steps. Log scale, because it drops by a lot.
ax1.plot(logged_steps, losses, "o-", color="#e76f51")
ax1.set_yscale("log")
ax1.set_title("Loss goes down while training")
ax1.set_xlabel("step")
ax1.set_ylabel("MSE (log scale)")
ax1.grid(alpha=0.3)

# Right: the data and the learned line
line_x = np.linspace(0, 11, 50)
ax2.scatter(hours, marks, color="#3b7dd8", alpha=0.7, label="learners")
ax2.plot(line_x, predict(line_x, w, b), color="#e76f51", linewidth=2,
         label=f"learned: marks = {w:.2f} * hours + {b:.2f}")
ax2.set_title("Hours studied vs marks")
ax2.set_xlabel("hours studied")
ax2.set_ylabel("marks")
ax2.legend()
ax2.grid(alpha=0.3)

save_and_show("gd_linear_regression.png")


# =============================================================================
# PRACTICE (try these yourself)
# =============================================================================
# 1. Change LEARNING_RATE to 0.001. How many steps until the loss is below 10?
#    Now try 0.03. What happens to the printed table? (hint: section 3)
# 2. Start from w = 10, b = 100 instead of 0, 0. Does it still find the
#    same answer?
# 3. Stop early: inside the loop, break when the loss changes by less than
#    0.0001 between steps. How many steps did it really need?
# 4. Add more noise: rng.normal(0, 15, ...). How far is w from 5 now?
#    Does gradient descent still match np.polyfit?
# 5. Scale the input first: x = (hours - hours.mean()) / hours.std().
#    Train on x with LEARNING_RATE = 0.1. Why does it now need FAR fewer
#    steps? (Scaling makes the "hill" round instead of a long thin valley.)
# 6. Change the loss to Mean ABSOLUTE Error: mean(|error|).
#    Its gradient for w is mean(sign(error) * x). Do you get a different line?
