L = [1, 2, 3]
it = iter(L)      # create an iterator over the list
it                # shows <list_iterator object ...>

print(it.__next__())     # 1  (same as next(it))
print(next(it))          # 2
print(next(it))          # 3
# next(it)          # raises StopIteration — the iterator is exhausted
for i in iter(L):
    print(i)

for i in L:
    print(i)
t = tuple(it)  # creates a tuple from the remaining items in the iterator (none left)
print(t) 
# Iterators can be materialized as lists or tuples by using the list() or tuple() constructor functions:
L1 = [1, 2, 3]
iterator = iter(L1)
t = tuple(iterator) #Once a tuple is created, you cannot change, add, or remove its items.
print(t) # prints (1, 2, 3) because this iterator is fresh (the earlier one, `it`, was exhausted)


# ---------------------------------------------------------------------------
# More iterator examples
# ---------------------------------------------------------------------------

# 1. Iterable vs iterator
#    iterable : can produce an iterator (list, str, tuple, dict, set, range...)
#    iterator : has __next__() and remembers its position
nums = [10, 20, 30]
print(hasattr(nums, "__iter__"), hasattr(nums, "__next__"))   # True False -> iterable only
it2 = iter(nums)
print(hasattr(it2, "__iter__"), hasattr(it2, "__next__"))     # True True  -> iterator
print(iter(it2) is it2)   # True: iter() on an iterator returns itself


# 2. Iterating over different built-in types
for ch in iter("abc"):
    print(ch)                         # a b c
d = {"x": 1, "y": 2}
for key in iter(d):                   # dict iterates over keys
    print(key, d[key])
for k, v in d.items():                # items() gives (key, value) pairs
    print(k, v)


# 3. next() with a default value (no StopIteration)
it3 = iter([1])
print(next(it3, "done"))              # 1
print(next(it3, "done"))              # done


# 4. Catching StopIteration manually (this is what a for loop does for you)
it4 = iter([1, 2])
while True:
    try:
        print(next(it4))
    except StopIteration:
        print("finished")
        break


# 5. Iterators are one-shot: they are used up after one pass
it5 = iter([1, 2, 3])
print(list(it5))                      # [1, 2, 3]
print(list(it5))                      # [] -> already exhausted


# 6. Partial consumption: loops continue where the iterator left off
it6 = iter(range(5))
print(next(it6), next(it6))           # 0 1
print(list(it6))                      # [2, 3, 4] -> the remaining items


# 7. Useful built-in iterators
for i, color in enumerate(["red", "green", "blue"], start=1):
    print(i, color)                   # 1 red, 2 green, 3 blue
for n, s in zip([1, 2, 3], ["a", "b", "c"]):
    print(n, s)                       # 1 a, 2 b, 3 c
print(list(map(lambda x: x * 2, [1, 2, 3])))      # [2, 4, 6]
print(list(filter(lambda x: x > 1, [1, 2, 3])))   # [2, 3]
print(list(reversed([1, 2, 3])))                  # [3, 2, 1]


# 8. Custom iterator class: needs __iter__ and __next__
class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self                   # the object is its own iterator

    def __next__(self):
        if self.current <= 0:
            raise StopIteration       # tells the loop to stop
        value = self.current
        self.current -= 1
        return value

for n in Countdown(3):
    print(n)                          # 3 2 1
print(list(Countdown(5)))             # [5, 4, 3, 2, 1]


# 9. Reusable iterable: __iter__ returns a NEW iterator each time
class Squares:
    def __init__(self, n):
        self.n = n

    def __iter__(self):
        return iter([i * i for i in range(self.n)])

sq = Squares(4)
print(list(sq))                       # [0, 1, 4, 9]
print(list(sq))                       # [0, 1, 4, 9] -> works again (not exhausted)


# 10. Generator function: the easiest way to build an iterator (uses yield)
def countdown(n):
    while n > 0:
        yield n                       # pauses here and hands back a value
        n -= 1

gen = countdown(3)
print(next(gen))                      # 3
print(list(gen))                      # [2, 1]

def fibonacci():
    a, b = 0, 1
    while True:                       # infinite sequence, generated lazily
        yield a
        a, b = b, a + b

fib = fibonacci()
print([next(fib) for _ in range(8)])  # [0, 1, 1, 2, 3, 5, 8, 13]


# 11. Generator expression: like a list comprehension, but lazy
gen_exp = (x * x for x in range(5))
print(next(gen_exp))                  # 0
print(sum(gen_exp))                   # 30 -> sum of the rest: 1+4+9+16


# 12. itertools: ready-made iterator tools
import itertools
print(list(itertools.islice(fibonacci(), 5)))      # [0, 1, 1, 2, 3] -> slice an infinite iterator
print(list(itertools.chain([1, 2], [3, 4])))       # [1, 2, 3, 4]
print(list(itertools.islice(itertools.count(10, 5), 3)))    # [10, 15, 20] -> infinite counter
print(list(itertools.islice(itertools.cycle("ab"), 5)))     # ['a', 'b', 'a', 'b', 'a'] -> repeats forever