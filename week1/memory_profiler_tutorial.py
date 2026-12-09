"""
=============================================================================
 memory_profiler - TUTORIAL
=============================================================================
memory_profiler measures how much RAM your Python code uses.

Install:   pip install memory_profiler
           (optional, for plots: pip install matplotlib)

Three ways to use it:
  1. @profile decorator   -> line-by-line memory report for a function
  2. memory_usage()       -> get memory numbers as Python values
  3. mprof (command line) -> record memory over time and plot it

Run this file:        python memory_profiler_tutorial.py

IMPORTANT (Windows/macOS): memory_usage((func, args, kwargs)) starts a helper
process that re-imports this file. So every call that RUNS code must sit
under `if __name__ == "__main__":` - otherwise it runs again and again.
Units: MiB (mebibytes, 1 MiB = 1024 * 1024 bytes).

How to read the line-by-line report:
  Mem usage  = total memory of the process AFTER that line ran
  Increment  = how much that single line added (+) or freed (-)
  Occurrences= how many times the line ran
"""

import gc
import time

from memory_profiler import memory_usage, profile


def section(title):
    if __name__ == "__main__":      # skip in memory_usage's helper process
        print(f"\n{'=' * 70}\n{title}\n{'=' * 70}")


# =============================================================================
# 1. @profile: LINE-BY-LINE REPORT
# =============================================================================
# Import `profile` from memory_profiler and put it on top of the function.
# When the function runs, a table is printed showing memory per line.
section("1. @profile - line by line report")


@profile
def create_big_list():
    small = [1] * 1000                      # tiny: almost no increment
    big = list(range(5_000_000))            # large: shows a big increment
    del big                                 # freed: shows a negative increment
    return small


if __name__ == "__main__":
    create_big_list()


# =============================================================================
# 2. LIST vs GENERATOR (the classic comparison)
# =============================================================================
# A list stores ALL values in memory. A generator makes one at a time, so its
# memory stays flat no matter how big the range is.
# NOTE: @profile traces every line executed, which makes loops/comprehensions
# very slow - so profiled functions use smaller sizes than the memory_usage()
# examples below (which do not trace lines).
section("2. List vs generator")


@profile
def sum_with_list():
    numbers = list(range(300_000))              # all values stored at once
    return sum(numbers)


@profile
def sum_with_generator():
    numbers = (i for i in range(300_000))       # values produced lazily
    return sum(numbers)


if __name__ == "__main__":
    sum_with_list()          # Increment for `numbers` line is large (~10 MiB)
    sum_with_generator()     # Increment is ~0 MiB


# =============================================================================
# 3. memory_usage(): MEASURE AS A NUMBER (no report table)
# =============================================================================
# memory_usage((function, args, kwargs)) runs the function and samples memory
# while it runs. It returns a list of readings in MiB.
# Use max(...) for the peak usage.
section("3. memory_usage() - peak memory as a value")


def build_list(n):
    data = [i for i in range(n)]
    return len(data)


if __name__ == "__main__":
    readings = memory_usage((build_list, (2_000_000,), {}), interval=0.05)
    print(f"samples taken : {len(readings)}")
    print(f"peak memory   : {max(readings):.1f} MiB")
    print(f"start -> peak : +{max(readings) - readings[0]:.1f} MiB")

    # Current memory of this process (no function): pass nothing
    print(f"current usage : {memory_usage()[0]:.1f} MiB")


# =============================================================================
# 4. COMPARE TWO APPROACHES PROGRAMMATICALLY
# =============================================================================
# Because memory_usage returns numbers, you can compare implementations.
section("4. Comparing implementations")


def with_list(n):
    return sum([i * i for i in range(n)])


def with_generator(n):
    return sum(i * i for i in range(n))


if __name__ == "__main__":
    N = 2_000_000
    peak_list = max(memory_usage((with_list, (N,), {}), interval=0.01))
    peak_gen = max(memory_usage((with_generator, (N,), {}), interval=0.01))
    print(f"list      peak: {peak_list:.1f} MiB")
    print(f"generator peak: {peak_gen:.1f} MiB")
    print(f"generator saves about {peak_list - peak_gen:.1f} MiB")


# =============================================================================
# 5. memory_usage(): return value, timestamps, retval
# =============================================================================
# retval=True   -> also get the function's return value
# timestamps=True -> each reading is (MiB, unix_time), useful for plots
# max_usage=True  -> directly return only the peak number
section("5. Useful memory_usage options")


def make_squares(n):
    return [i * i for i in range(n)]


if __name__ == "__main__":
    peak, result = memory_usage(
        (make_squares, (1_000_000,), {}),
        max_usage=True,       # only return the peak
        retval=True,          # also return what the function returned
        interval=0.05,
    )
    print(f"peak: {peak:.1f} MiB, result length: {len(result)}")


# =============================================================================
# 6. MEMORY LEAK EXAMPLE: data that is never released
# =============================================================================
# Objects stay in memory while something still references them.
# Here a global list keeps growing, so memory keeps rising on every call.
section("6. Spotting a 'leak' (growing cache)")

_cache = []   # global: lives forever


@profile
def leaky(n):
    _cache.append([0] * n)       # kept alive by _cache -> memory stays used


@profile
def not_leaky(n):
    temp = [0] * n               # freed when the function ends
    return len(temp)


if __name__ == "__main__":
    for _ in range(3):
        leaky(500_000)               # "Mem usage" climbs each call
    not_leaky(500_000)               # "Mem usage" returns to baseline afterwards

    # Fix a leak: remove references, then optionally force garbage collection.
    _cache.clear()
    gc.collect()


# =============================================================================
# 7. DIFFERENT DATA STRUCTURES, DIFFERENT MEMORY
# =============================================================================
section("7. Data structure memory")


@profile
def structures():
    as_list = list(range(1_000_000))                       # list of int objects
    as_tuple = tuple(range(1_000_000))                     # slightly smaller
    as_set = set(range(1_000_000))                         # larger (hash table)
    as_dict = {i: i for i in range(1_000_000)}             # largest
    return len(as_list), len(as_tuple), len(as_set), len(as_dict)


if __name__ == "__main__":
    structures()


# =============================================================================
# 8. CHANGING OUTPUT: precision and writing to a file
# =============================================================================
# @profile(precision=4) -> more decimals in the report
# @profile(stream=f)    -> write the report to a file instead of the screen
section("8. precision and stream options")


@profile(precision=4)
def precise():
    x = [0] * 100_000
    return len(x)


if __name__ == "__main__":
    precise()

    with open("memory_report.log", "w") as log_file:

        @profile(stream=log_file)
        def logged():
            return len([0] * 1_000_000)

        logged()
    print("Report written to memory_report.log")


# =============================================================================
# 9. mprof: MEMORY OVER TIME (command line)
# =============================================================================
# memory_profiler also installs a command called `mprof`. Use it to see how
# memory changes over the whole run, not per line.
#
#   mprof run memory_profiler_tutorial.py   # runs the script, records data
#   mprof plot                              # opens a graph (needs matplotlib)
#   mprof list                              # lists recorded runs
#   mprof clean                             # deletes recorded data files
#
# Mark just certain functions in the graph with the `@profile` decorator:
# they appear as shaded bands on the plot.
#
# You can also run the line-by-line mode from the command line without
# importing profile:
#
#   python -m memory_profiler memory_profiler_tutorial.py
#
# (In that mode the @profile decorator is injected automatically, so
# you don't need the `from memory_profiler import profile` line.)


# =============================================================================
# 10. JUPYTER / IPYTHON MAGIC (reference only)
# =============================================================================
#   %load_ext memory_profiler
#   %memit [i for i in range(1_000_000)]      # peak memory of one statement
#   %mprun -f my_function my_function(arg)    # line-by-line for a function
#
# Output of %memit looks like:
#   peak memory: 120.5 MiB, increment: 38.2 MiB


# =============================================================================
# SUMMARY / TIPS
# =============================================================================
if __name__ == "__main__":
  print("""
SUMMARY
 * @profile            -> which LINE uses memory
 * memory_usage()      -> peak/current memory as numbers (good for tests)
 * mprof run / plot    -> memory over TIME
 * Increment column    -> memory added by that one line
 * Use generators instead of lists when you only need to loop once.
 * Memory is freed only when no references remain; clear caches / del big
   objects and call gc.collect() if you need to release it sooner.
 * Profiling slows the code down; use it for investigation, not in production.
 * Numbers vary slightly between runs because Python and the OS manage
   memory in blocks (the 'Increment' is approximate).
""")
