"""
=============================================================================
 PLOTS WITH MATPLOTLIB - SIMPLE EXAMPLES FOR BEGINNERS
=============================================================================
Setup (once):   pip install matplotlib pandas
Run:            python plots_with_matplotlib.py

What is matplotlib?
  * matplotlib is THE basic Python library for drawing charts.
  * pandas, seaborn and many other tools use it underneath.

What happens when you run this file:
  * Every chart is SAVED as a .png image in a "plots" folder next to this file.
  * Every chart also OPENS in a window. Look at it, then CLOSE the window
    and the script continues with the next chart.
  * Don't want the windows?  Set SHOW_PLOTS = False below. The PNG files
    are still saved.

Part A  The basics (line, bar, histogram, scatter, several charts together)
Part B  Practical exercise: marks histogram + attendance vs marks scatter
"""

from pathlib import Path

# "pyplot" is the part of matplotlib you use to draw.
# "plt" is the short name everyone uses (like "pd" for pandas).
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# True  -> show each chart in a window (close it to continue)
# False -> only save the PNG files, no windows
SHOW_PLOTS = True

# Folder where the PNG files go: <folder of this file>/plots
# Path(__file__).parent = the folder this .py file is in
PLOTS_DIR = Path(__file__).parent / "plots"
PLOTS_DIR.mkdir(exist_ok=True)          # create it if it doesn't exist yet


# A small helper that prints a big heading, so the output is easy to read.
def section(title):
    print(f"\n{'=' * 70}\n{title}\n{'=' * 70}")


# Every chart ends the same way: save it, maybe show it, then close it.
# Putting that in one function means we don't repeat these lines 10 times.
def save_and_show(filename):
    path = PLOTS_DIR / filename
    # dpi = dots per inch (image sharpness)
    # bbox_inches="tight" = cut off extra white space around the chart
    plt.savefig(path, dpi=100, bbox_inches="tight")
    print("Saved:", path)
    if SHOW_PLOTS:
        plt.show()          # opens the window and WAITS until you close it
    plt.close()             # free the memory used by this chart


# #############################################################################
# PART A - THE BASICS
# #############################################################################
# Every chart needs at least 3 labels so a reader knows what they're seeing:
#   1. a TITLE         -> what is this chart about?
#   2. an X-axis label -> what is along the bottom?
#   3. a Y-axis label  -> what is up the side?


# =============================================================================
# 1. YOUR FIRST CHART: A LINE PLOT
# =============================================================================
section("1. First line plot")

weeks = [1, 2, 3, 4, 5, 6]               # x values (along the bottom)
test_marks = [55, 60, 58, 70, 75, 82]    # y values (up the side)

plt.plot(weeks, test_marks)              # draw a line through the points
plt.title("My Test Marks Over 6 Weeks")  # 1. title
plt.xlabel("Week")                       # 2. x-axis label
plt.ylabel("Marks (out of 100)")         # 3. y-axis label
save_and_show("01_first_line_plot.png")


# =============================================================================
# 2. MAKING IT LOOK NICER: colour, markers, legend, grid
# =============================================================================
section("2. Styling a line plot")

asha = [55, 60, 58, 70, 75, 82]
ravi = [65, 62, 70, 68, 72, 78]

# color     -> line colour ("blue", "red", "green", or codes like "#1f77b4")
# marker    -> a symbol on each point: "o" circle, "s" square, "^" triangle
# linestyle -> "-" solid, "--" dashed, ":" dotted
# label     -> the name shown in the legend
plt.plot(weeks, asha, color="blue", marker="o", linestyle="-", label="Asha")
plt.plot(weeks, ravi, color="orange", marker="s", linestyle="--", label="Ravi")

plt.title("Asha vs Ravi: Weekly Test Marks")
plt.xlabel("Week")
plt.ylabel("Marks (out of 100)")
plt.legend()                    # shows the box that says which line is who
plt.grid(True, alpha=0.3)       # light background grid (alpha = transparency)
plt.ylim(0, 100)                # y-axis from 0 to 100 (marks can't go outside)
save_and_show("02_styled_line_plot.png")


# =============================================================================
# 3. THE RECOMMENDED WAY: fig, ax = plt.subplots()
# =============================================================================
section("3. fig and ax")

# So far we used plt.title(), plt.xlabel() ... That's fine for quick charts.
# Most real code uses this style instead:
#
#   fig = the whole picture (the window / the PNG file)
#   ax  = one chart inside the picture (axes = the area with the x and y axis)
#
# With "ax" the method names start with "set_":
#   plt.title()   -> ax.set_title()
#   plt.xlabel()  -> ax.set_xlabel()
#   plt.ylabel()  -> ax.set_ylabel()

fig, ax = plt.subplots(figsize=(8, 4))   # figsize = (width, height) in inches

ax.plot(weeks, asha, marker="o", label="Asha")
ax.set_title("Same Chart, Using fig and ax")
ax.set_xlabel("Week")
ax.set_ylabel("Marks (out of 100)")
ax.legend()
save_and_show("03_fig_and_ax.png")

# Why bother? When you have SEVERAL charts in one picture (section 7),
# each one has its own ax, so you always know which chart you're changing.


# =============================================================================
# 4. BAR CHART - compare categories
# =============================================================================
section("4. Bar chart")

# Use a bar chart to COMPARE groups (e.g. average marks of each class)
classes = ["10A", "10B", "10C"]
avg_marks = [74.7, 59.5, 88.0]      # results from the data cleaning lesson

fig, ax = plt.subplots()
bars = ax.bar(classes, avg_marks, color=["#4c72b0", "#dd8452", "#55a868"])

ax.set_title("Average Marks by Class")
ax.set_xlabel("Class")
ax.set_ylabel("Average marks")
ax.set_ylim(0, 100)

# Write the number on top of each bar
ax.bar_label(bars, fmt="%.1f")
save_and_show("04_bar_chart.png")


# =============================================================================
# 5. HISTOGRAM - how are values spread out?
# =============================================================================
section("5. Histogram")

# A histogram puts values into "bins" (ranges) and counts how many fall
# in each bin. It answers: "how many learners scored 40-50, 50-60, ...?"
#
# Bar chart vs histogram:
#   bar chart -> one bar per CATEGORY (10A, 10B, 10C)
#   histogram -> one bar per RANGE of numbers (40-50, 50-60 ...)

scores = [45, 52, 58, 61, 63, 65, 67, 70, 71, 72, 74, 78, 80, 85, 91]

fig, ax = plt.subplots()

# bins=[40, 50, 60, ...] -> the edges of each range
# edgecolor="black"      -> a line between bars so you can see each bin
ax.hist(scores, bins=[40, 50, 60, 70, 80, 90, 100], edgecolor="black")

ax.set_title("How Many Learners Scored in Each Range")
ax.set_xlabel("Marks")
ax.set_ylabel("Number of learners")
save_and_show("05_histogram.png")

# Tip: bins=5 (a single number) lets matplotlib choose 5 equal ranges itself.


# =============================================================================
# 6. SCATTER PLOT - is there a relationship between two numbers?
# =============================================================================
section("6. Scatter plot")

# Each DOT is one learner: x = hours studied, y = marks.
# If the dots go up from left to right -> more study, more marks.
hours = [1, 2, 2, 3, 4, 5, 5, 6, 7, 8]
marks = [40, 45, 52, 55, 60, 66, 63, 72, 80, 85]

fig, ax = plt.subplots()
ax.scatter(hours, marks, color="purple", s=60)   # s = size of each dot

ax.set_title("Hours Studied vs Marks")
ax.set_xlabel("Hours studied per week")
ax.set_ylabel("Marks")
ax.grid(True, alpha=0.3)
save_and_show("06_scatter.png")


# =============================================================================
# 7. SEVERAL CHARTS IN ONE PICTURE
# =============================================================================
section("7. Several charts side by side")

# plt.subplots(1, 2) -> 1 row, 2 columns = 2 charts next to each other.
# axes is now a LIST of charts: axes[0] is the left one, axes[1] the right one.
fig, axes = plt.subplots(1, 2, figsize=(11, 4))

axes[0].bar(classes, avg_marks)
axes[0].set_title("Average Marks by Class")
axes[0].set_xlabel("Class")
axes[0].set_ylabel("Average marks")

axes[1].plot(weeks, asha, marker="o")
axes[1].set_title("Asha's Weekly Marks")
axes[1].set_xlabel("Week")
axes[1].set_ylabel("Marks")

fig.suptitle("Two Charts in One Figure")   # one big title above both charts
fig.tight_layout()                          # stop the charts overlapping
save_and_show("07_two_charts.png")


# =============================================================================
# 8. PLOTTING STRAIGHT FROM A pandas DATAFRAME
# =============================================================================
section("8. Plotting from pandas")

# pandas has a .plot() shortcut that uses matplotlib underneath.
df = pd.DataFrame({
    "week": weeks,
    "Asha": asha,
    "Ravi": ravi,
})

# kind="line" / "bar" / "hist" / "scatter" ...
# It returns an ax, so you can still add labels the normal way.
ax = df.plot(x="week", y=["Asha", "Ravi"], kind="line", marker="o")
ax.set_title("Weekly Marks (drawn with pandas .plot)")
ax.set_xlabel("Week")
ax.set_ylabel("Marks")
save_and_show("08_pandas_plot.png")


# #############################################################################
# PART B - PRACTICAL EXERCISE
# #############################################################################
# Task:        Plot marks as a HISTOGRAM and attendance vs marks as a SCATTER.
# Validation:  Both charts include a title and labeled axes.
# Evidence:    The saved PNG files:
#                plots/exercise_marks_histogram.png
#                plots/exercise_attendance_vs_marks.png


# =============================================================================
# 9. THE LEARNERS DATA
# =============================================================================
section("9. Exercise: learners data")

learners = pd.DataFrame({
    "name": ["Asha", "Ravi", "Meera", "John", "Priya", "Arjun", "Sneha",
             "Kiran", "Neha", "Rahul", "Pooja", "Vikram", "Anita", "Rohan",
             "Divya", "Sameer", "Kavya", "Nikhil", "Isha", "Manoj"],
    "marks": [85, 76, 78, 64, 88, 55, 95, 70, 81, 47,
              57, 66, 90, 58, 84, 42, 77, 69, 74, 61],
    "attendance": [90, 80, 85, 70, 92, 78, 98, 88, 76, 70,
                   92, 62, 83, 85, 95, 48, 70, 60, 91, 55],
})
print(learners.head())
print("Learners:", len(learners))


# =============================================================================
# 10. CHART 1 - HISTOGRAM OF MARKS
# =============================================================================
section("10. Chart 1: histogram of marks")

fig, ax = plt.subplots(figsize=(8, 5))

ax.hist(
    learners["marks"],                        # the column to count
    bins=[40, 50, 60, 70, 80, 90, 100],       # ranges: 40-49, 50-59, ... 90-100
    color="#4c72b0",
    edgecolor="black",
)

# A dashed red line at the pass mark makes the chart easier to read
ax.axvline(50, color="red", linestyle="--", label="Pass mark (50)")

# --- the validation rule: title + both axis labels ---
ax.set_title("Distribution of Learner Marks")
ax.set_xlabel("Marks (out of 100)")
ax.set_ylabel("Number of learners")

ax.set_yticks(range(0, 7))                    # whole numbers only (no "2.5 learners")
ax.legend()
ax.grid(axis="y", alpha=0.3)                  # horizontal grid lines only

# Remember the title and labels so section 12 can check them
hist_file = "exercise_marks_histogram.png"
hist_title, hist_xlabel, hist_ylabel = ax.get_title(), ax.get_xlabel(), ax.get_ylabel()
save_and_show(hist_file)


# =============================================================================
# 11. CHART 2 - SCATTER: ATTENDANCE vs MARKS
# =============================================================================
section("11. Chart 2: attendance vs marks")

fig, ax = plt.subplots(figsize=(8, 5))

# Colour each dot: green if passed, red if failed
passed = learners["marks"] >= 50
ax.scatter(learners.loc[passed, "attendance"], learners.loc[passed, "marks"],
           color="green", s=70, label="Pass")
ax.scatter(learners.loc[~passed, "attendance"], learners.loc[~passed, "marks"],
           color="red", s=70, label="Fail")      # ~ means "NOT passed"

# Trend line: np.polyfit finds the straight line that best fits the dots.
#   deg=1 -> a straight line  y = slope * x + intercept
slope, intercept = np.polyfit(learners["attendance"], learners["marks"], deg=1)
x_line = np.array([40, 100])
ax.plot(x_line, slope * x_line + intercept, color="gray", linestyle="--",
        label="Trend line")

# Write each learner's name next to their dot (optional, but nice)
for _, row in learners.iterrows():
    ax.annotate(row["name"], (row["attendance"], row["marks"]),
                fontsize=7, xytext=(4, 4), textcoords="offset points")

# --- the validation rule: title + both axis labels ---
ax.set_title("Attendance vs Marks")
ax.set_xlabel("Attendance (%)")
ax.set_ylabel("Marks (out of 100)")

ax.legend()
ax.grid(True, alpha=0.3)

scatter_file = "exercise_attendance_vs_marks.png"
scatter_title, scatter_xlabel, scatter_ylabel = ax.get_title(), ax.get_xlabel(), ax.get_ylabel()
save_and_show(scatter_file)

# corr() measures how strongly two columns move together:
#   close to +1 -> both go up together, 0 -> no relationship, -1 -> opposite
corr = learners["attendance"].corr(learners["marks"])
print(f"Correlation between attendance and marks: {corr:.2f}")
print("So: learners who attend more tend to score higher.")


# =============================================================================
# 12. VALIDATION - BOTH CHARTS HAVE A TITLE AND LABELED AXES
# =============================================================================
section("12. Validation")

# We saved each chart's title and labels above with get_title(),
# get_xlabel() and get_ylabel(). An empty label would be "" (empty text).
charts = {
    hist_file:    (hist_title, hist_xlabel, hist_ylabel),
    scatter_file: (scatter_title, scatter_xlabel, scatter_ylabel),
}

for filename, (title, xlabel, ylabel) in charts.items():
    print(f"\n{filename}")
    print(f"  title   : {title!r}")
    print(f"  x label : {xlabel!r}")
    print(f"  y label : {ylabel!r}")

    # assert stops the program with a message if something is missing
    assert title, f"{filename} has no title!"
    assert xlabel, f"{filename} has no x-axis label!"
    assert ylabel, f"{filename} has no y-axis label!"

    # also check the PNG file really exists (this is your evidence)
    assert (PLOTS_DIR / filename).exists(), f"{filename} was not saved!"
    print("  PNG saved:", PLOTS_DIR / filename)

print("\nVALIDATION PASSED: both charts have a title and labeled axes")


# =============================================================================
# PRACTICE (try these yourself)
# =============================================================================
# 1. Change the histogram to bins=4. What changes? Which bins do you prefer?
# 2. Make a bar chart of each learner's marks (20 bars). Hint: if the names
#    overlap, use  ax.tick_params(axis="x", rotation=45)
# 3. Draw the histogram and the scatter plot side by side in ONE figure
#    with plt.subplots(1, 2) and save it as one PNG.
# 4. Make a pie chart of Pass vs Fail counts with ax.pie(...).
#    (hint: learners["marks"].ge(50).value_counts())
# 5. Remove ax.set_xlabel(...) from the scatter plot and run again.
#    Watch the validation in section 12 catch it!
