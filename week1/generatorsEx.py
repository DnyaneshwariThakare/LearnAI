# Generators are a special class of functions that simplify the task of writing iterators.
# generators return an iterator that returns a stream of values.

# ---------------------------------------------------------------------------
# 1. A basic generator: a function that uses `yield` instead of `return`
# ---------------------------------------------------------------------------
def simple_gen():
    print("start")
    yield 1          # pause here and hand back 1
    print("middle")
    yield 2          # resume here on the next next() call
    print("end")
    yield 3

g = simple_gen()     # nothing runs yet! calling it only creates the generator
print(type(g))       # <class 'generator'>
print(next(g))       # prints "start", then 1
print(next(g))       # prints "middle", then 2
print(next(g))       # prints "end", then 3
# next(g)            # would raise StopIteration: the function finished


# ---------------------------------------------------------------------------
# 2. Using a generator in a for loop (handles StopIteration for you)
# ---------------------------------------------------------------------------
def count_up(limit):
    n = 1
    while n <= limit:
        yield n
        n += 1

for x in count_up(3):
    print(x)                 # 1 2 3
print(list(count_up(5)))     # [1, 2, 3, 4, 5]
print(sum(count_up(100)))    # 5050


# ---------------------------------------------------------------------------
# 3. return vs yield: return ends the function, yield pauses it
# ---------------------------------------------------------------------------
def first_n_squares_list(n):         # builds the WHOLE list in memory
    return [i * i for i in range(n)]

def first_n_squares_gen(n):          # produces one value at a time
    for i in range(n):
        yield i * i

print(first_n_squares_list(5))       # [0, 1, 4, 9, 16]
print(list(first_n_squares_gen(5)))  # [0, 1, 4, 9, 16]


# ---------------------------------------------------------------------------
# 4. Memory efficiency: generators are lazy
# ---------------------------------------------------------------------------
import sys
big_list = [i for i in range(1_000_000)]
big_gen = (i for i in range(1_000_000))
print(sys.getsizeof(big_list))   # ~8 MB
print(sys.getsizeof(big_gen))    # ~200 bytes, regardless of size


# ---------------------------------------------------------------------------
# 5. Infinite generators (only possible because values are made on demand)
# ---------------------------------------------------------------------------
def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

fib = fibonacci()
print([next(fib) for _ in range(10)])   # [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]

def take(n, iterable):                    # grab the first n items
    for _, item in zip(range(n), iterable):
        yield item
print(list(take(5, fibonacci())))         # [0, 1, 1, 2, 3]


# ---------------------------------------------------------------------------
# 6. Generator expressions: like list comprehensions, but with ( ) and lazy
# ---------------------------------------------------------------------------
squares = (x * x for x in range(5))
print(next(squares))        # 0
print(list(squares))        # [1, 4, 9, 16] -> the rest
print(sum(x for x in range(10) if x % 2 == 0))   # 20 (no extra brackets needed)


# ---------------------------------------------------------------------------
# 7. Generators are one-shot: once exhausted, they are empty
# ---------------------------------------------------------------------------
g = count_up(3)
print(list(g))              # [1, 2, 3]
print(list(g))              # []  -> create a new generator to reuse


# ---------------------------------------------------------------------------
# 8. Pipelines: chain generators to process data step by step
# ---------------------------------------------------------------------------
def numbers():
    for i in range(1, 11):
        yield i

def evens(source):
    for n in source:
        if n % 2 == 0:
            yield n

def squared(source):
    for n in source:
        yield n * n

print(list(squared(evens(numbers()))))   # [4, 16, 36, 64, 100]


# ---------------------------------------------------------------------------
# 9. Reading a big file lazily (one line at a time, never the whole file)
# ---------------------------------------------------------------------------
def read_lines(path):
    with open(path) as f:
        for line in f:                   # file objects are iterators too
            yield line.rstrip("\n")

# for line in read_lines("big.txt"):
#     print(line)


# ---------------------------------------------------------------------------
# 10. yield from: delegate to another iterable/generator
# ---------------------------------------------------------------------------
def chain_two(a, b):
    yield from a             # same as: for x in a: yield x
    yield from b

print(list(chain_two([1, 2], "ab")))     # [1, 2, 'a', 'b']

def flatten(nested):                     # recursive generator
    for item in nested:
        if isinstance(item, list):
            yield from flatten(item)
        else:
            yield item
print(list(flatten([1, [2, [3, 4]], 5])))   # [1, 2, 3, 4, 5]


# ---------------------------------------------------------------------------
# 11. send(): pass a value INTO a running generator
# ---------------------------------------------------------------------------
def running_average():
    total, count, avg = 0, 0, None
    while True:
        value = yield avg        # yield sends avg out, receives the next value in
        total += value
        count += 1
        avg = total / count

avg = running_average()
next(avg)                        # "prime" it: run up to the first yield
print(avg.send(10))              # 10.0
print(avg.send(20))              # 15.0
print(avg.send(30))              # 20.0


# ---------------------------------------------------------------------------
# 12. close() and throw(): control a generator from outside
# ---------------------------------------------------------------------------
def worker():
    try:
        while True:
            yield "working"
    except GeneratorExit:        # raised by close()
        print("cleaning up")
    finally:
        print("worker closed")

w = worker()
print(next(w))                   # working
w.close()                        # stops the generator, runs cleanup code


# ---------------------------------------------------------------------------
# 13. Generator as a method: make a class iterable
# ---------------------------------------------------------------------------
class Playlist:
    def __init__(self, songs):
        self.songs = songs

    def __iter__(self):          # a generator replaces __next__/StopIteration
        for song in self.songs:
            yield song

for song in Playlist(["A", "B", "C"]):
    print(song)                  # A B C


# ---------------------------------------------------------------------------
# 14. Generator vs. iterator class: same result, far less code
# ---------------------------------------------------------------------------
class CountdownIter:             # long way
    def __init__(self, start):
        self.current = start
    def __iter__(self):
        return self
    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1

def countdown_gen(start):        # short way
    while start > 0:
        yield start
        start -= 1

print(list(CountdownIter(3)), list(countdown_gen(3)))   # [3, 2, 1] [3, 2, 1]
