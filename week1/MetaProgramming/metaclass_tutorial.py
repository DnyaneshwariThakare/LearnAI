"""
=============================================================================
 METACLASSES - A SIMPLE TUTORIAL
=============================================================================
Run:  python metaclass_tutorial.py

Big idea:
    object   is created by a  class
    class    is created by a  METACLASS      (default metaclass = `type`)

So a metaclass is "the class of a class". It lets you customise what happens
at the moment a class is DEFINED (not when an instance is created).
"""


def section(title):
    print(f"\n{'=' * 70}\n{title}\n{'=' * 70}")


# =============================================================================
# 1. CLASSES ARE OBJECTS, AND `type` BUILDS THEM
# =============================================================================
section("1. type is the default metaclass")


class Dog:
    pass


d = Dog()
print(type(d))     # <class '__main__.Dog'>  -> d is an instance of Dog
print(type(Dog))   # <class 'type'>          -> Dog is an instance of type

# The `class` statement is just shorthand for calling type(name, bases, dict):
Cat = type(
    "Cat",                                  # class name
    (),                                     # base classes (a tuple)
    {"sound": "Meow", "speak": lambda self: self.sound},   # attributes/methods
)
print(Cat().speak())   # Meow


# =============================================================================
# 2. YOUR FIRST METACLASS
# =============================================================================
# A metaclass is a class that inherits from `type`.
# __new__ runs once for every class that uses this metaclass, at the moment
# the class is defined. Its arguments describe the class being built:
#     mcs        -> the metaclass itself (like `cls` for a normal classmethod)
#     name       -> the new class's name, e.g. "Car"
#     bases      -> tuple of its parent classes
#     namespace  -> dict of everything defined in the class body
section("2. A simple metaclass")


class Meta(type):
    def __new__(mcs, name, bases, namespace):
        print(f"[Meta] building class '{name}' with members: "
              f"{[k for k in namespace if not k.startswith('__')]}")
        return super().__new__(mcs, name, bases, namespace)   # really build it


# Choose a metaclass with  metaclass=...  in the class header.
class Car(metaclass=Meta):          # <- the print above happens RIGHT HERE,
    wheels = 4                      #    before any Car() is ever created

    def drive(self):
        return "vroom"


print("Class defined. No instances yet.")
c = Car()                           # creating an instance does NOT run Meta.__new__
print(type(Car))                    # <class '__main__.Meta'>


# =============================================================================
# 3. USE CASE 1: MODIFY A CLASS AUTOMATICALLY
# =============================================================================
# Because we receive the namespace dict before the class exists, we can add
# or change things. Here every class gets a `created_by` attribute and all
# method names are checked.
section("3. Injecting attributes")


class AddInfo(type):
    def __new__(mcs, name, bases, namespace):
        namespace["created_by"] = "AddInfo metaclass"
        namespace["class_label"] = name.upper()
        return super().__new__(mcs, name, bases, namespace)


class Product(metaclass=AddInfo):
    pass


print(Product.created_by)    # AddInfo metaclass
print(Product.class_label)   # PRODUCT


# =============================================================================
# 4. USE CASE 2: ENFORCE RULES (VALIDATION)
# =============================================================================
# The metaclass can refuse to create a class that breaks a rule. The error
# happens when the class is DEFINED, so mistakes show up immediately.
section("4. Enforcing rules")


class RequireDocstring(type):
    def __new__(mcs, name, bases, namespace):
        if not namespace.get("__doc__"):
            raise TypeError(f"Class '{name}' must have a docstring")
        return super().__new__(mcs, name, bases, namespace)


class Documented(metaclass=RequireDocstring):
    """I have a docstring, so I am fine."""


try:
    class Undocumented(metaclass=RequireDocstring):
        pass
except TypeError as e:
    print("Error:", e)


# Second rule: all method names must be lowercase (snake_case style).
class LowercaseMethods(type):
    def __new__(mcs, name, bases, namespace):
        for key, value in namespace.items():
            if callable(value) and not key.startswith("__") and key != key.lower():
                raise TypeError(f"Method '{key}' must be lowercase")
        return super().__new__(mcs, name, bases, namespace)


class GoodStyle(metaclass=LowercaseMethods):
    def save_data(self): ...


try:
    class BadStyle(metaclass=LowercaseMethods):
        def SaveData(self): ...
except TypeError as e:
    print("Error:", e)


# =============================================================================
# 5. USE CASE 3: AUTO-REGISTER CLASSES (PLUGIN REGISTRY)
# =============================================================================
# Every class that uses (or inherits) the metaclass is stored in a dict.
# __init__ runs AFTER __new__, once the class object exists.
section("5. Automatic registry")


class RegistryMeta(type):
    registry = {}                      # shared dict: name -> class

    def __init__(cls, name, bases, namespace):
        super().__init__(name, bases, namespace)
        if bases:                      # skip the base class itself
            RegistryMeta.registry[name] = cls


class Plugin(metaclass=RegistryMeta):  # base class
    pass


class CsvPlugin(Plugin): ...           # subclasses inherit the metaclass,
class JsonPlugin(Plugin): ...          # so they register automatically


print(list(RegistryMeta.registry))     # ['CsvPlugin', 'JsonPlugin']
print(RegistryMeta.registry["JsonPlugin"]())   # create an object by name


# =============================================================================
# 6. USE CASE 4: SINGLETON (ONLY ONE INSTANCE)
# =============================================================================
# Defining __call__ on a metaclass changes what happens when you do `Class()`.
# (__new__/__init__ = when the CLASS is defined; __call__ = when you CALL it.)
section("6. Singleton via __call__")


class Singleton(type):
    _instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in Singleton._instances:
            Singleton._instances[cls] = super().__call__(*args, **kwargs)
        return Singleton._instances[cls]


class Config(metaclass=Singleton):
    def __init__(self):
        print("Config created (this prints only once)")


a = Config()
b = Config()
print(a is b)    # True -> the same object


# =============================================================================
# 7. ORDER OF EVENTS
# =============================================================================
section("7. Order of events")


class Trace(type):
    def __new__(mcs, name, bases, ns):
        print("1. Trace.__new__   -> class object is created")
        return super().__new__(mcs, name, bases, ns)

    def __init__(cls, name, bases, ns):
        print("2. Trace.__init__  -> class object is initialised")
        super().__init__(name, bases, ns)

    def __call__(cls, *args, **kwargs):
        print("3. Trace.__call__  -> someone wrote Thing()")
        return super().__call__(*args, **kwargs)


class Thing(metaclass=Trace):
    def __init__(self):
        print("4. Thing.__init__  -> the instance is initialised")


Thing()


# =============================================================================
# 8. SIMPLER ALTERNATIVES (TRY THESE FIRST!)
# =============================================================================
section("8. Alternatives")


# a) __init_subclass__: a hook that runs when a subclass is defined.
#    Does the registry job from section 5 without a metaclass.
class Base:
    subclasses = []

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        Base.subclasses.append(cls.__name__)


class A(Base): ...
class B(Base): ...


print(Base.subclasses)   # ['A', 'B']


# b) Class decorator: modify a class after it is created.
def add_hello(cls):
    cls.hello = lambda self: f"Hello from {type(self).__name__}"
    return cls


@add_hello
class Person: ...


print(Person().hello())


# =============================================================================
# SUMMARY
# =============================================================================
print("""
SUMMARY
 * Object -> made by a class. Class -> made by a metaclass (default: type).
 * Custom metaclass = a class that inherits from `type`; use it with
       class X(metaclass=Meta): ...
 * Meta.__new__ / __init__ -> run when a class is DEFINED
   Meta.__call__           -> runs when the class is CALLED (X())
 * Typical uses: validation, auto-registration, adding members, singletons.
 * Subclasses automatically inherit their parent's metaclass.
 * Prefer __init_subclass__, class decorators or class factories if they
   are enough. Reach for a metaclass only when you need to control class
   creation itself.
""")
