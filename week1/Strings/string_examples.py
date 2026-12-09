"""Examples of Python strings and their built-in methods/functions."""
import sys

sys.stdout.reconfigure(encoding="utf-8")  # avoid Windows console encoding errors


def section(title):
    print(f"\n=== {title} ===")


# ---------------------------------------------------------------- Creation
section("Creating strings")
s1 = 'single quotes'
s2 = "double quotes"
s3 = """triple quotes
span multiple lines"""
raw = r"C:\new\table"  # raw string: backslashes are literal
print(s1, s2, s3, raw, sep="\n")

# ---------------------------------------------------------------- Indexing / slicing
section("Indexing and slicing")
text = "Hello, World"
print(text[0])        # H
print(text[-1])       # d
print(text[0:5])      # Hello
print(text[7:])       # World
print(text[::2])      # every 2nd char
print(text[::-1])     # reversed

# ---------------------------------------------------------------- Basic functions
section("Built-in functions on strings")
print(len(text))              # length
print(str(123))               # convert to string
print(sorted("python"))       # list of sorted characters
print(max("python"), min("python"))
print("lo" in text, "xyz" not in text)  # membership
print(ord("A"), chr(97))      # char <-> code point

# ---------------------------------------------------------------- Case methods
section("Case methods")
t = "hello wORLD python"
print(t.upper())        # HELLO WORLD PYTHON
print(t.lower())        # hello world python
print(t.title())        # Hello World Python
print(t.capitalize())   # Hello world python
print(t.swapcase())     # HELLO WORLD PYTHON swapped
print("Straße".casefold())  # aggressive lowercase for comparisons

# ---------------------------------------------------------------- Searching
section("Searching")
s = "banana"
print(s.find("an"))        # 1  (-1 if not found)
print(s.rfind("an"))       # 3
print(s.index("na"))       # 2  (raises ValueError if not found)
print(s.rindex("na"))      # 4
print(s.count("a"))        # 3
print(s.startswith("ban"), s.endswith("na"))

# ---------------------------------------------------------------- Modifying
section("Replace / strip")
print("a-b-c".replace("-", "+"))        # a+b+c
print("a-b-c".replace("-", "+", 1))     # a+b-c
padded = "   spaced out   "
print(f"[{padded.strip()}]")    # both sides
print(f"[{padded.lstrip()}]")   # left
print(f"[{padded.rstrip()}]")   # right
print("xxhixx".strip("x"))      # hi
print("prefix_name".removeprefix("prefix_"))
print("name.txt".removesuffix(".txt"))

# ---------------------------------------------------------------- Split / join
section("Split and join")
csv = "apple,banana,cherry"
parts = csv.split(",")
print(parts)
print("a b  c".split())               # splits on any whitespace
print("a,b,c,d".split(",", 2))        # max 2 splits
print("a,b,c,d".rsplit(",", 1))
print("line1\nline2\nline3".splitlines())
print("-".join(parts))
print("key=value=x".partition("="))   # ('key', '=', 'value=x')
print("key=value=x".rpartition("="))  # ('key=value', '=', 'x')

# ---------------------------------------------------------------- Alignment
section("Alignment and padding")
print("hi".center(10, "*"))   # ****hi****
print("hi".ljust(6, "."))     # hi....
print("hi".rjust(6, "."))     # ....hi
print("42".zfill(5))          # 00042
print("a\tb".expandtabs(4))

# ---------------------------------------------------------------- Checks
section("Checking content (is... methods)")
print("abc".isalpha())        # True
print("123".isdigit())        # True
print("123".isnumeric())      # True
print("abc123".isalnum())     # True
print("   ".isspace())        # True
print("abc".islower(), "ABC".isupper(), "Hello World".istitle())
print("my_var".isidentifier())
print("abc".isascii())
print("hello".isprintable())

# ---------------------------------------------------------------- Formatting
section("Formatting")
name, age, pi = "Alice", 30, 3.14159265
print(f"{name} is {age} years old")                # f-string
print(f"pi = {pi:.2f}")                            # 2 decimals
print(f"{age:05d} | {age:>6} | {age:<6} | {age:^6}")
print(f"{1234567:,}")                              # thousands separator
print(f"{0.256:.1%}")                              # percent
print(f"{255:#x} {255:b} {255:o}")                 # hex, binary, octal
print(f"{name!r}")                                 # repr
print(f"{age = }")                                 # self-documenting
print("{} is {}".format(name, age))                # str.format
print("{1} {0}".format("world", "hello"))
print("{n} is {a}".format(n=name, a=age))
print("%s is %d, pi=%.2f" % (name, age, pi))       # old-style
print("{name}".format_map({"name": "Bob"}))

# ---------------------------------------------------------------- Translate
section("translate / maketrans")
table = str.maketrans("aeiou", "12345")
print("education".translate(table))                # 3d2c1t45n
print("hello".translate(str.maketrans("", "", "l")))  # delete chars -> heo

# ---------------------------------------------------------------- Encoding
section("Encoding / decoding")
encoded = "héllo".encode("utf-8")
print(encoded)                  # b'h\xc3\xa9llo'
print(encoded.decode("utf-8"))  # héllo

# ---------------------------------------------------------------- Immutability & ops
section("Immutability, concatenation, repetition, comparison")
a = "py"
b = a + "thon"        # concatenation creates a new string
print(b, a * 3)       # repetition
print("apple" < "banana", "a" == "A")
try:
    a[0] = "P"
except TypeError as e:
    print("Strings are immutable:", e)

# ---------------------------------------------------------------- Escape sequences
section("Escape sequences")
print("Tab:\tTabbed")
print("Newline:\nNext line")
print("Quote: \"quoted\" and 'single'")
print("Backslash: \\")
print("Unicode: \u2764 \N{GREEK SMALL LETTER ALPHA}")

# ---------------------------------------------------------------- Iteration
section("Iteration")
for i, ch in enumerate("abc"):
    print(i, ch)

# ---------------------------------------------------------------- Practical examples
section("Practical examples")
word = "Racecar"
print(word, "is palindrome:", word.lower() == word.lower()[::-1])
sentence = "the quick brown fox"
print(" ".join(w.capitalize() for w in sentence.split()))
from collections import Counter
print(Counter("mississippi").most_common(2))
print("".join(c for c in "a1b2c3" if c.isdigit()))
