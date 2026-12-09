# =============================================================================
# PYTHON DICTIONARIES - SIMPLE EXAMPLES
# =============================================================================
# A dictionary (dict) stores data as KEY: VALUE pairs.
#   * Keys must be unique and immutable (str, int, float, tuple...).
#   * Values can be anything (numbers, strings, lists, other dicts...).
#   * Since Python 3.7 a dict remembers the order items were inserted.
#   * Lookup by key is very fast.
#
# Run this file:  python dictionaryEx.py


# -----------------------------------------------------------------------------
# 1. CREATING A DICTIONARY
# -----------------------------------------------------------------------------
student = {"name": "Asha", "age": 20, "course": "Python"}   # curly braces
print(student)                       # {'name': 'Asha', 'age': 20, 'course': 'Python'}

empty = {}                           # empty dictionary
also_empty = dict()                  # same thing using the dict() constructor
by_keywords = dict(name="Ravi", age=22)          # keys become strings
from_pairs = dict([("a", 1), ("b", 2)])          # from a list of (key, value) pairs
print(by_keywords, from_pairs)

keys = ["x", "y", "z"]
same_value = dict.fromkeys(keys, 0)  # every key gets the same value
print(same_value)                    # {'x': 0, 'y': 0, 'z': 0}


# -----------------------------------------------------------------------------
# 2. ACCESSING VALUES
# -----------------------------------------------------------------------------
print(student["name"])               # Asha  -> use the key inside [ ]
# print(student["email"])            # KeyError! the key does not exist

print(student.get("age"))            # 20
print(student.get("email"))          # None  -> .get() does NOT raise an error
print(student.get("email", "N/A"))   # N/A   -> second argument is a default value


# -----------------------------------------------------------------------------
# 3. ADDING AND CHANGING ITEMS
# -----------------------------------------------------------------------------
student["email"] = "asha@example.com"   # new key -> item is added
student["age"] = 21                     # existing key -> value is replaced
print(student)

student.update({"age": 22, "city": "Pune"})   # add/change several at once
print(student)

# setdefault: return the value if the key exists, otherwise add it with a default
student.setdefault("country", "India")
student.setdefault("name", "Someone else")    # key exists -> nothing changes
print(student["country"], student["name"])    # India Asha


# -----------------------------------------------------------------------------
# 4. REMOVING ITEMS
# -----------------------------------------------------------------------------
removed = student.pop("city")           # remove a key and RETURN its value
print(removed)                          # Pune
print(student.pop("zip", "not found"))  # default avoids KeyError for a missing key

last = student.popitem()                # remove and return the LAST inserted pair
print(last)                             # ('country', 'India')

del student["email"]                    # delete a key (KeyError if missing)
print(student)

copy_for_clear = {"a": 1, "b": 2}
copy_for_clear.clear()                  # remove everything
print(copy_for_clear)                   # {}


# -----------------------------------------------------------------------------
# 5. CHECKING IF A KEY EXISTS
# -----------------------------------------------------------------------------
print("name" in student)                # True   -> `in` checks KEYS only
print("Asha" in student)                # False  -> "Asha" is a value, not a key
print("Asha" in student.values())       # True   -> use .values() to check values
print("phone" not in student)           # True


# -----------------------------------------------------------------------------
# 6. LOOPING THROUGH A DICTIONARY
# -----------------------------------------------------------------------------
marks = {"maths": 90, "science": 85, "english": 78}

for key in marks:                       # looping directly gives the KEYS
    print(key)

for value in marks.values():            # .values() gives the VALUES
    print(value)

for key, value in marks.items():        # .items() gives (key, value) pairs
    print(f"{key} -> {value}")

print(list(marks.keys()))               # ['maths', 'science', 'english']
print(list(marks.values()))             # [90, 85, 78]
print(list(marks.items()))              # [('maths', 90), ('science', 85), ...]
print(len(marks))                       # 3 -> number of pairs


# -----------------------------------------------------------------------------
# 7. DICTIONARY COMPREHENSION
# -----------------------------------------------------------------------------
# Build a dict in one line:  {key_expr: value_expr for item in iterable}
squares = {n: n * n for n in range(1, 6)}
print(squares)                          # {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

passed = {k: v for k, v in marks.items() if v >= 80}      # with a condition
print(passed)                           # {'maths': 90, 'science': 85}

swapped = {v: k for k, v in marks.items()}                # swap keys and values
print(swapped)                          # {90: 'maths', 85: 'science', 78: 'english'}


# -----------------------------------------------------------------------------
# 8. NESTED DICTIONARIES (dict inside a dict)
# -----------------------------------------------------------------------------
school = {
    "student1": {"name": "Asha", "marks": 90},
    "student2": {"name": "Ravi", "marks": 75},
}
print(school["student1"]["name"])       # Asha -> first key, then inner key
school["student2"]["marks"] = 80        # change an inner value
school["student3"] = {"name": "Meena", "marks": 88}   # add a new inner dict

for sid, info in school.items():
    print(sid, info["name"], info["marks"])


# -----------------------------------------------------------------------------
# 9. MERGING DICTIONARIES
# -----------------------------------------------------------------------------
d1 = {"a": 1, "b": 2}
d2 = {"b": 20, "c": 3}                  # note: "b" is in both

merged = d1 | d2                        # Python 3.9+: right side wins on clashes
print(merged)                           # {'a': 1, 'b': 20, 'c': 3}

merged2 = {**d1, **d2}                  # unpacking works in older versions too
print(merged2)                          # {'a': 1, 'b': 20, 'c': 3}


# -----------------------------------------------------------------------------
# 10. COPYING (assignment does NOT copy!)
# -----------------------------------------------------------------------------
original = {"a": 1, "b": 2}
alias = original                        # same dict, just a second name
alias["a"] = 99
print(original)                         # {'a': 99, 'b': 2} -> original changed too!

copy1 = original.copy()                 # a real (shallow) copy
copy1["a"] = 1
print(original["a"], copy1["a"])        # 99 1 -> independent now

# Shallow copy shares inner objects. Use deepcopy for nested data.
import copy
nested = {"scores": [1, 2]}
shallow = nested.copy()
deep = copy.deepcopy(nested)
nested["scores"].append(3)
print(shallow["scores"], deep["scores"])    # [1, 2, 3] [1, 2]


# -----------------------------------------------------------------------------
# 11. SORTING A DICTIONARY
# -----------------------------------------------------------------------------
# Dicts keep insertion order, so sort by building a new dict.
print(dict(sorted(marks.items())))                          # sorted by key
print(dict(sorted(marks.items(), key=lambda p: p[1])))      # sorted by value (low -> high)
print(dict(sorted(marks.items(), key=lambda p: p[1], reverse=True)))  # high -> low

print(max(marks, key=marks.get))        # maths -> key with the highest value
print(sum(marks.values()))              # 253   -> total of all values


# -----------------------------------------------------------------------------
# 12. COMMON PATTERN: COUNTING THINGS
# -----------------------------------------------------------------------------
text = "banana"
counts = {}
for ch in text:
    counts[ch] = counts.get(ch, 0) + 1  # start at 0 if the letter is new
print(counts)                           # {'b': 1, 'a': 3, 'n': 2}

# The standard library does the same thing for you:
from collections import Counter, defaultdict
print(Counter(text))                    # Counter({'a': 3, 'n': 2, 'b': 1})

# defaultdict: missing keys are created automatically with a default value
groups = defaultdict(list)
for word in ["apple", "avocado", "banana", "blueberry", "cherry"]:
    groups[word[0]].append(word)        # group words by first letter
print(dict(groups))
# {'a': ['apple', 'avocado'], 'b': ['banana', 'blueberry'], 'c': ['cherry']}


# -----------------------------------------------------------------------------
# 13. WHAT CAN BE A KEY?
# -----------------------------------------------------------------------------
valid = {1: "int", "a": "str", (1, 2): "tuple", 3.5: "float"}   # immutable keys OK
print(valid[(1, 2)])                    # tuple

try:
    bad = {[1, 2]: "list"}              # lists are mutable -> not allowed
except TypeError as e:
    print("Error:", e)                  # unhashable type: 'list'

dup = {"a": 1, "a": 2}                  # duplicate key: the last value wins
print(dup)                              # {'a': 2}


# -----------------------------------------------------------------------------
# 14. MINI EXAMPLE: PHONE BOOK
# -----------------------------------------------------------------------------
phone_book = {"Asha": "98220", "Ravi": "98330"}
phone_book["Meena"] = "98440"           # add a contact
phone_book["Ravi"] = "98999"            # update a contact
del phone_book["Asha"]                  # delete a contact

name = "Meena"
if name in phone_book:
    print(f"{name}: {phone_book[name]}")
else:
    print(f"{name} not found")

for person, number in sorted(phone_book.items()):    # print alphabetically
    print(f"{person:<8} {number}")


# =============================================================================
# QUICK REFERENCE
# =============================================================================
# d[key]               get value (KeyError if missing)
# d.get(key, default)  get value safely
# d[key] = value       add or change
# d.update(other)      add/change many
# d.pop(key, default)  remove and return value
# d.popitem()          remove and return last pair
# del d[key]           remove key
# key in d             does the key exist?
# d.keys() / .values() / .items()    views for looping
# d.copy()             shallow copy
# d.clear()            remove everything
# len(d)               number of pairs
# d1 | d2              merge (3.9+)
