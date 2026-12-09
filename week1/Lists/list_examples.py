"""Examples of Python lists and their built-in methods/functions."""
import sys

sys.stdout.reconfigure(encoding="utf-8")  # avoid Windows console encoding errors


def section(title):
    print(f"\n=== {title} ===")


# ---------------------------------------------------------------- Creation
section("Creating lists")
empty = []
nums = [1, 2, 3, 4, 5]
mixed = [1, "two", 3.0, True, None, [5, 6]]
from_range = list(range(1, 6))
from_string = list("abc")
repeated = [0] * 5
print(empty, nums, mixed, from_range, from_string, repeated, sep="\n")

# ---------------------------------------------------------------- Indexing / slicing
section("Indexing and slicing")
lst = [10, 20, 30, 40, 50, 60]
print(lst[0], lst[-1])     # first, last
print(lst[1:4])            # [20, 30, 40]
print(lst[:3])             # [10, 20, 30]
print(lst[3:])             # [40, 50, 60]
print(lst[::2])            # every 2nd item
print(lst[::-1])           # reversed copy
nested = [[1, 2], [3, 4]]
print(nested[1][0])        # 3

# ---------------------------------------------------------------- Adding items
section("Adding items: append / extend / insert")
a = [1, 2, 3]
a.append(4)                # add one item at end
print(a)
a.extend([5, 6])           # add many items at end
print(a)
a.insert(0, 0)             # insert at index
print(a)
a += [7]                   # same effect as extend
print(a)
print([1, 2] + [3, 4])     # concatenation creates a new list

# ---------------------------------------------------------------- Removing items
section("Removing items: remove / pop / del / clear")
b = [1, 2, 3, 2, 4, 5]
b.remove(2)                # removes first occurrence of value
print(b)
print(b.pop())             # removes and returns last item
print(b.pop(0))            # removes and returns item at index
print(b)
del b[0]                   # delete by index
print(b)
c = [1, 2, 3, 4, 5, 6]
del c[1:3]                 # delete a slice
print(c)
c.clear()                  # remove everything
print(c)

# ---------------------------------------------------------------- Searching
section("Searching: index / count / in")
d = ["a", "b", "c", "b", "a", "b"]
print(d.index("b"))        # 1
print(d.index("b", 2))     # search starting at index 2 -> 3
print(d.count("b"))        # 3
print("c" in d, "z" not in d)

# ---------------------------------------------------------------- Sorting / reversing
section("Sorting and reversing")
e = [5, 2, 9, 1, 7]
print(sorted(e))                   # new sorted list, original untouched
print(sorted(e, reverse=True))
e.sort()                           # in-place
print(e)
e.sort(reverse=True)
print(e)
words = ["banana", "Apple", "cherry", "date"]
print(sorted(words))                           # uppercase sorts first
print(sorted(words, key=str.lower))            # case-insensitive
print(sorted(words, key=len))                  # by length
e.reverse()                                    # in-place reverse
print(e)
print(list(reversed(e)))                       # reversed iterator -> list

# ---------------------------------------------------------------- Copying
section("Copying")
orig = [[1, 2], [3, 4]]
alias = orig               # same object
shallow = orig.copy()      # also list(orig) or orig[:]
orig[0].append(99)
print("alias  :", alias)
print("shallow:", shallow)  # inner lists are shared!
import copy
deep = copy.deepcopy(orig)
orig[0].append(100)
print("deep   :", deep)     # unaffected

# ---------------------------------------------------------------- Built-in functions
section("Built-in functions on lists")
n = [4, 8, 15, 16, 23, 42]
print(len(n), sum(n), min(n), max(n))
print(sum(n) / len(n))             # average
print(any([0, 0, 1]), all([1, 1, 0]))
print(list(enumerate(["a", "b", "c"], start=1)))
print(list(zip([1, 2, 3], ["a", "b", "c"])))
print(list(map(lambda x: x * 2, n)))
print(list(filter(lambda x: x % 2 == 0, n)))

# ---------------------------------------------------------------- Iteration
section("Iteration")
for item in ["x", "y", "z"]:
    print(item, end=" ")
print()
for i, item in enumerate(["x", "y", "z"]):
    print(i, item)
for p, q in zip([1, 2, 3], [10, 20, 30]):
    print(p, q)

# ---------------------------------------------------------------- List comprehensions
section("List comprehensions")
print([x ** 2 for x in range(1, 6)])
print([x for x in range(20) if x % 3 == 0])
print([x if x % 2 == 0 else -x for x in range(6)])         # conditional expression
print([(x, y) for x in [1, 2] for y in "ab"])               # nested loops
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print([item for row in matrix for item in row])             # flatten
print([list(col) for col in zip(*matrix)])                  # transpose

# ---------------------------------------------------------------- Unpacking
section("Unpacking")
first, second, *rest = [1, 2, 3, 4, 5]
print(first, second, rest)
head, *middle, tail = [1, 2, 3, 4, 5]
print(head, middle, tail)
x, y = 1, 2
x, y = y, x                                                 # swap
print(x, y)

# ---------------------------------------------------------------- Slice assignment
section("Slice assignment")
s = [1, 2, 3, 4, 5]
s[1:3] = [20, 30, 40]      # replace slice (length may differ)
print(s)
s[::2] = [0, 0, 0]    # extended slice needs same length
print(s)
s[1:1] = ["new"]           # insert via empty slice
print(s)

# ---------------------------------------------------------------- Comparison
section("Comparison and equality")
print([1, 2, 3] == [1, 2, 3])
print([1, 2, 3] < [1, 2, 4])       # lexicographic
print([1, 2] is [1, 2])            # False: different objects

# ---------------------------------------------------------------- Practical examples
section("Practical examples")
dupes = [3, 1, 2, 3, 1, 4]
print(list(set(dupes)))                         # remove dupes (order lost)
print(list(dict.fromkeys(dupes)))               # remove dupes, keep order
print(sorted(set(dupes)))                       # unique + sorted
scores = [88, 92, 79, 65, 95]
print("top 3:", sorted(scores, reverse=True)[:3])
print("index of max:", scores.index(max(scores)))
big = list(range(1, 11))
print("chunks:", [big[i:i + 3] for i in range(0, len(big), 3)])
people = [("Ann", 30), ("Bob", 25), ("Cy", 35)]
print(sorted(people, key=lambda p: p[1]))       # sort tuples by 2nd field
stack = []
stack.append(1); stack.append(2)
print("stack pop:", stack.pop())                # LIFO
from collections import deque
queue = deque([1, 2, 3])
print("queue pop:", queue.popleft())            # FIFO (list.pop(0) is O(n))
print(", ".join(str(i) for i in [1, 2, 3]))     # list -> string
