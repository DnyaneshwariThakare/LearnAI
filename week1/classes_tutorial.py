"""
=============================================================================
 PYTHON CLASSES - A COMPLETE TUTORIAL
=============================================================================
Run this file (python classes_tutorial.py) and read the comments alongside
the printed output. Each numbered section teaches one concept.

Topics:
  1.  What is a class / object
  2.  __init__ (constructor), instance attributes
  3.  Class attributes vs instance attributes
  4.  Instance methods, classmethods, staticmethods
  5.  Encapsulation (public / _protected / __private)
  6.  Properties (getters / setters)
  7.  Dunder (magic) methods: __str__, __repr__, __eq__, __add__, __len__ ...
  8.  Inheritance, super(), method overriding
  9.  Multiple inheritance & MRO
 10.  Polymorphism & duck typing
 11.  Abstract classes
 12.  Composition ("has-a")
 13.  Dataclasses
 14.  __slots__
 15.  Context managers, iterators, callable objects
 16.  Best practices summary
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field


def section(title):
    """Helper to print a visible heading for each section."""
    print(f"\n{'=' * 70}\n{title}\n{'=' * 70}")


# =============================================================================
# 1. WHAT IS A CLASS?
# =============================================================================
# A class is a BLUEPRINT. An object (instance) is a thing built from it.
# Think: class = cookie cutter, object = cookie.
section("1. Basic class and object")


class Dog:
    """A minimal class. `pass` means 'empty body'."""
    pass


d1 = Dog()  # Create (instantiate) an object by "calling" the class
d2 = Dog()  # Each call makes a NEW, independent object
print(type(d1))      # <class '__main__.Dog'>
print(d1 is d2)      # False - two different objects
print(isinstance(d1, Dog))  # True - d1 is an instance of Dog


# =============================================================================
# 2. __init__ AND INSTANCE ATTRIBUTES
# =============================================================================
# __init__ runs automatically when an object is created. It sets up the
# object's initial data. `self` is the object being created/used; Python
# passes it automatically as the first argument of every instance method.
section("2. __init__ and instance attributes")


class Person:
    def __init__(self, name, age):
        # These are INSTANCE attributes: each object has its own copy.
        self.name = name
        self.age = age

    def greet(self):
        # Methods access the object's data through `self`.
        return f"Hi, I'm {self.name} and I'm {self.age} years old."


alice = Person("Alice", 30)
bob = Person("Bob", 25)
print(alice.greet())
print(bob.greet())
alice.age = 31  # Attributes can be changed freely (by default)
print(alice.age, bob.age)  # Changing alice doesn't affect bob


# =============================================================================
# 3. CLASS ATTRIBUTES vs INSTANCE ATTRIBUTES
# =============================================================================
# Class attribute: defined in the class body, SHARED by all instances.
# Instance attribute: defined via self.x, UNIQUE to each instance.
section("3. Class attributes vs instance attributes")


class Car:
    wheels = 4          # class attribute (shared)
    count = 0           # shared counter of how many cars exist

    def __init__(self, brand):
        self.brand = brand      # instance attribute (per object)
        Car.count += 1          # modify the shared one via the CLASS name

c1 = Car("Toyota")
c2 = Car("Honda")
print(c1.wheels, c2.wheels, Car.wheels)  # 4 4 4
print("Cars created:", Car.count)         # 2

# GOTCHA: assigning via an instance creates a NEW instance attribute that
# shadows the class attribute - it does NOT change the shared one.
c1.wheels = 6
print(c1.wheels, c2.wheels, Car.wheels)  # 6 4 4

# GOTCHA 2: mutable class attributes (list/dict) are shared and can surprise:
class BadTeam:
    members = []  # shared by ALL teams - usually a bug!

class GoodTeam:
    def __init__(self):
        self.members = []  # each team gets its own list

a, b = BadTeam(), BadTeam()
a.members.append("x")
print("BadTeam b.members:", b.members)    # ['x'] - leaked into b!
g1, g2 = GoodTeam(), GoodTeam()
g1.members.append("x")
print("GoodTeam g2.members:", g2.members)  # [] - independent


# =============================================================================
# 4. INSTANCE METHODS, CLASSMETHODS, STATICMETHODS
# =============================================================================
# - instance method: gets `self`; works with one object's data.
# - @classmethod:    gets `cls` (the class); used for alternative constructors
#                    or to work with class-level data.
# - @staticmethod:   gets nothing automatically; a plain utility function that
#                    lives inside the class for organisation.
section("4. Instance, class and static methods")


class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    # Instance method
    def to_fahrenheit(self):
        return self.celsius * 9 / 5 + 32

    # Class method used as an ALTERNATIVE CONSTRUCTOR
    @classmethod
    def from_fahrenheit(cls, f):
        return cls((f - 32) * 5 / 9)  # cls(...) == Temperature(...)

    # Static method: doesn't need self or cls
    @staticmethod
    def is_valid(celsius):
        return celsius >= -273.15  # absolute zero

t = Temperature(100)
print(t.to_fahrenheit())                 # 212.0
t2 = Temperature.from_fahrenheit(212)    # alternative constructor
print(t2.celsius)                        # 100.0
print(Temperature.is_valid(-300))        # False


# =============================================================================
# 5. ENCAPSULATION: PUBLIC, _PROTECTED, __PRIVATE
# =============================================================================
# Python has no strict access control; it uses naming CONVENTIONS:
#   name     -> public
#   _name    -> "protected": internal use, please don't touch from outside
#   __name   -> "private": name-mangled to _ClassName__name to avoid
#               accidental clashes in subclasses (still reachable if forced)
section("5. Encapsulation")


class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner          # public
        self._bank_code = "BK01"    # protected by convention
        self.__balance = balance    # private (name-mangled)

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.__balance += amount

    def withdraw(self, amount):
        if amount > self.__balance:
            raise ValueError("Insufficient funds")
        self.__balance -= amount

    def get_balance(self):
        return self.__balance

acc = BankAccount("Alice", 100)
acc.deposit(50)
print(acc.get_balance())               # 150
# print(acc.__balance)                 # AttributeError - mangled name
print(acc._BankAccount__balance)       # 150 - possible, but don't do this!


# =============================================================================
# 6. PROPERTIES (getters, setters, computed attributes)
# =============================================================================
# @property lets you use method logic with plain attribute syntax (obj.x).
# Great for validation and for values computed on the fly.
section("6. Properties")


class Circle:
    def __init__(self, radius):
        self.radius = radius        # goes through the setter below!

    @property
    def radius(self):               # getter: c.radius
        return self._radius

    @radius.setter
    def radius(self, value):        # setter: c.radius = 5
        if value < 0:
            raise ValueError("Radius cannot be negative")
        self._radius = value

    @property
    def area(self):                 # read-only computed property
        return 3.14159 * self._radius ** 2

c = Circle(2)
print(c.radius, round(c.area, 2))   # 2 12.57
c.radius = 5                        # runs validation
try:
    c.radius = -1
except ValueError as e:
    print("Error:", e)
# c.area = 10  -> AttributeError (no setter, so it's read-only)


# =============================================================================
# 7. DUNDER (MAGIC) METHODS
# =============================================================================
# Methods named __like_this__ let your objects work with Python's built-in
# syntax and functions: print(), ==, +, len(), [], in, for, etc.
section("7. Dunder / magic methods")


class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __repr__(self):
        # Unambiguous, developer-friendly. Ideally valid code to recreate it.
        return f"Vector({self.x}, {self.y})"

    def __str__(self):
        # Readable, user-friendly. Used by print() and str().
        return f"({self.x}, {self.y})"

    def __eq__(self, other):             # v1 == v2
        return isinstance(other, Vector) and (self.x, self.y) == (other.x, other.y)

    def __add__(self, other):            # v1 + v2
        return Vector(self.x + other.x, self.y + other.y)

    def __mul__(self, scalar):           # v * 3
        return Vector(self.x * scalar, self.y * scalar)

    def __rmul__(self, scalar):          # 3 * v  (reflected version)
        return self * scalar

    def __neg__(self):                   # -v
        return Vector(-self.x, -self.y)

    def __abs__(self):                   # abs(v)
        return (self.x ** 2 + self.y ** 2) ** 0.5

    def __bool__(self):                  # bool(v) / if v:
        return bool(self.x or self.y)

    def __len__(self):                   # len(v)
        return 2

    def __getitem__(self, i):            # v[0], v[1]  (also enables iteration)
        return (self.x, self.y)[i]

    def __contains__(self, item):        # 3 in v
        return item in (self.x, self.y)

    def __hash__(self):                  # needed if you define __eq__ and want
        return hash((self.x, self.y))    # to use objects in sets / dict keys

v1, v2 = Vector(1, 2), Vector(3, 4)
print(v1)                 # __str__  -> (1, 2)
print(repr(v1))           # __repr__ -> Vector(1, 2)
print(v1 + v2)            # (4, 6)
print(v1 * 3, 3 * v1)     # (3, 6) (3, 6)
print(-v1, abs(v2))       # (-1, -2) 5.0
print(v1 == Vector(1, 2)) # True
print(len(v1), v1[0], 2 in v1)
print(list(v1))           # [1, 2] - iteration works through __getitem__
print({v1, Vector(1, 2)}) # set keeps only one - thanks to __hash__/__eq__

# Other handy ones: __lt__/__le__/__gt__/__ge__ (comparison/sorting),
# __call__, __enter__/__exit__, __iter__/__next__, __getattr__, __del__.


# =============================================================================
# 8. INHERITANCE, super(), OVERRIDING
# =============================================================================
# A child class reuses (inherits) everything from a parent class ("is-a").
# It can add new things or OVERRIDE existing methods.
section("8. Inheritance")


class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes a sound"

    def describe(self):
        return f"I am {self.name}"


class Cat(Animal):                      # Cat inherits from Animal
    def __init__(self, name, indoor=True):
        super().__init__(name)          # call the PARENT's __init__
        self.indoor = indoor            # add something new

    def speak(self):                    # override parent's method
        return f"{self.name} says Meow"


class Puppy(Animal):                    # another child of Animal
    def speak(self):
        # Extend rather than fully replace parent behaviour with super()
        return super().speak() + " ... specifically: Woof!"

cat = Cat("Tom")
pup = Puppy("Rex")
print(cat.speak())
print(pup.speak())
print(cat.describe())                   # inherited, not redefined
print(isinstance(cat, Animal), issubclass(Cat, Animal))  # True True
print(isinstance(cat, Puppy))           # False


# =============================================================================
# 9. MULTIPLE INHERITANCE AND MRO
# =============================================================================
# A class can have several parents. Python resolves which method to use via
# the MRO (Method Resolution Order), computed with the C3 algorithm.
# Inspect it with ClassName.__mro__ or ClassName.mro().
section("9. Multiple inheritance & MRO")


class Flyer:
    def move(self):
        return "flying"

class Swimmer:
    def move(self):
        return "swimming"

class Duck(Flyer, Swimmer):   # Flyer comes first => its move() wins
    pass

print(Duck().move())          # flying
print([c.__name__ for c in Duck.__mro__])  # ['Duck','Flyer','Swimmer','object']

# Cooperative super() in a diamond-shaped hierarchy:
class A:
    def hello(self):
        return "A"

class B(A):
    def hello(self):
        return "B>" + super().hello()

class C(A):
    def hello(self):
        return "C>" + super().hello()

class D(B, C):
    def hello(self):
        return "D>" + super().hello()

print(D().hello())            # D>B>C>A  (follows the MRO, A runs only once)

# Mixins: small classes that add one behaviour, meant to be combined.
class JsonMixin:
    def to_json(self):
        import json
        return json.dumps(self.__dict__)

class User(JsonMixin):
    def __init__(self, name):
        self.name = name

print(User("Ann").to_json())  # {"name": "Ann"}


# =============================================================================
# 10. POLYMORPHISM & DUCK TYPING
# =============================================================================
# Polymorphism: different classes offer the same interface, so one piece of
# code works with all of them. Python uses "duck typing": if it walks like a
# duck and quacks like a duck, it's a duck - no common parent required.
section("10. Polymorphism & duck typing")


class Robot:
    def speak(self):
        return "Beep boop"

def make_it_speak(thing):
    # Doesn't care about the type - only that .speak() exists.
    print(thing.speak())

for obj in (cat, pup, Robot()):
    make_it_speak(obj)


# =============================================================================
# 11. ABSTRACT CLASSES
# =============================================================================
# An abstract class defines a REQUIRED interface. It cannot be instantiated;
# subclasses must implement all @abstractmethod methods.
section("11. Abstract classes")


class Shape(ABC):
    @abstractmethod
    def area(self):
        """Every shape must be able to compute its area."""

    def describe(self):                 # concrete method shared by subclasses
        return f"{type(self).__name__} with area {self.area():.2f}"


class Rectangle(Shape):
    def __init__(self, w, h):
        self.w, self.h = w, h

    def area(self):
        return self.w * self.h


class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)

try:
    Shape()                             # TypeError: can't instantiate abstract
except TypeError as e:
    print("Error:", e)

for s in (Rectangle(2, 3), Square(4)):
    print(s.describe())


# =============================================================================
# 12. COMPOSITION ("HAS-A")
# =============================================================================
# Instead of inheriting, an object can CONTAIN other objects. Prefer
# composition when the relationship is "has a", not "is a". It's more
# flexible and avoids deep inheritance trees.
section("12. Composition")


class Engine:
    def start(self):
        return "Engine started"


class Truck:
    def __init__(self):
        self.engine = Engine()          # Truck HAS-A Engine

    def start(self):
        return f"Truck: {self.engine.start()}"

print(Truck().start())


# =============================================================================
# 13. DATACLASSES
# =============================================================================
# @dataclass auto-generates __init__, __repr__, __eq__ (and more) from type
# annotated fields - perfect for classes that mainly hold data.
section("13. Dataclasses")


@dataclass
class Point:
    x: float
    y: float = 0.0                       # default value


@dataclass(frozen=True, order=True)      # frozen=immutable, order=sortable
class Version:
    major: int
    minor: int = 0


@dataclass
class Student:
    name: str
    grades: list = field(default_factory=list)  # safe mutable default!

    def __post_init__(self):             # runs right after generated __init__
        self.name = self.name.title()

print(Point(1, 2))                       # Point(x=1, y=2)
print(Point(1) == Point(1, 0.0))         # True - __eq__ generated
print(sorted([Version(2, 1), Version(1, 9)]))
s = Student("john doe")
s.grades.append(90)
print(s)
try:
    Version(1).major = 5                 # frozen => immutable
except Exception as e:
    print("Error:", type(e).__name__)


# =============================================================================
# 14. __slots__
# =============================================================================
# By default objects store attributes in a per-instance dict. __slots__
# fixes the allowed attributes: saves memory and blocks typos/new attributes.
section("14. __slots__")


class Tiny:
    __slots__ = ("a", "b")

    def __init__(self, a, b):
        self.a, self.b = a, b

t = Tiny(1, 2)
try:
    t.c = 3                              # not in __slots__
except AttributeError as e:
    print("Error:", e)


# =============================================================================
# 15. CONTEXT MANAGERS, ITERATORS, CALLABLES
# =============================================================================
section("15. Context managers, iterators, callable objects")


# Context manager: works with the `with` statement; guarantees cleanup.
class Timer:
    def __enter__(self):
        import time
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc, tb):
        import time
        print(f"Elapsed: {time.perf_counter() - self.start:.6f}s")
        return False                     # False => don't swallow exceptions

with Timer():
    sum(range(100000))


# Iterator: supports `for x in obj` via __iter__ and __next__.
class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self                      # the object is its own iterator

    def __next__(self):
        if self.current <= 0:
            raise StopIteration          # signals the loop to end
        self.current -= 1
        return self.current + 1

print(list(Countdown(3)))                # [3, 2, 1]


# Callable object: __call__ lets an instance be used like a function.
class Multiplier:
    def __init__(self, factor):
        self.factor = factor

    def __call__(self, x):
        return x * self.factor

double = Multiplier(2)
print(double(21))                        # 42
print(callable(double))                  # True


# =============================================================================
# 16. INTROSPECTION & BEST PRACTICES
# =============================================================================
section("16. Introspection & best practices")

p = Person("Zed", 40)
print(p.__dict__)                        # instance attributes as a dict
print(hasattr(p, "name"), getattr(p, "age"), getattr(p, "nope", "default"))
setattr(p, "city", "Pune")               # add attribute dynamically
print(p.city)
print([m for m in dir(p) if not m.startswith("_")])  # public names

print("""
BEST PRACTICES
 * Class names use CapWords (BankAccount); methods/attributes use snake_case.
 * Always define __repr__ (and __str__ if the output is for end users).
 * Never use mutable default args (def f(x=[])) or mutable class attributes
   for per-object data - create them in __init__.
 * Prefer composition over deep inheritance; use mixins sparingly.
 * Call super().__init__(...) in subclasses so parents initialise properly.
 * Use @property for validation instead of getX()/setX() methods.
 * Use @dataclass for simple data-holding classes.
 * Use ABC + @abstractmethod when subclasses must follow an interface.
 * If you define __eq__, also think about __hash__.
""")
