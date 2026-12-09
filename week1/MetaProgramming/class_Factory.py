# =============================================================================
# CLASS FACTORY: a function that BUILDS and RETURNS a brand-new class
# =============================================================================
# In Python, classes are objects just like numbers or lists. That means a
# function can create a class, return it, and you can store it in a variable.
# This pattern is called a "class factory" and is a basic form of
# metaprogramming (code that creates code).
#
# This example builds "logger" classes. Each logger class prints a message
# prefixed with its own label (DEBUG, ERROR, ...) and can respond to ANY
# method name, even ones that were never written.


def create_logger_class(name):
    """
    Creates a class with automatic logging of method calls.

    `name` is the label printed in front of every message, e.g. "DEBUG".
    Returns the class itself (not an instance).
    """

    # A class defined INSIDE a function is created fresh every time the
    # function runs. So each call to create_logger_class() gives a different,
    # independent Logger class.
    class Logger:
        def __init__(self):
            # `name` is not a parameter of __init__; it comes from the outer
            # function. The class "remembers" it (this is a closure). That is
            # how DebugLogger and ErrorLogger end up with different labels.
            self.name = name

        def log(self, message):
            # A normal method: prints the message with the label in front.
            print(f"[{self.name}] {message}")

        def __getattr__(self, method_name):
            # SPECIAL METHOD. Python calls __getattr__ ONLY when it fails to
            # find an attribute the normal way (not in the instance, not in
            # the class). So:
            #   debug.log   -> found normally, __getattr__ is NOT called
            #   debug.name  -> found normally, __getattr__ is NOT called
            #   debug.save  -> not found anywhere -> __getattr__("save") runs
            #
            # We use that hook to invent a method on the fly.

            # `method` is a small function created each time an unknown
            # attribute is requested. It captures `method_name` (the name the
            # caller typed) and `self` via closure.
            def method(*args):
                # *args collects any positional arguments into a tuple.
                self.log(f"Called {method_name} with args: {args}")

            # Return the function. Python then calls it with the arguments:
            #   debug.save("mydata")  ==  debug.__getattr__("save")("mydata")
            return method

    # Return the class object (no parentheses -> we are not creating an
    # instance here, we are handing back the class).
    return Logger


# Create different logger classes.
# Each is a separate class with its own `name` baked in.
DebugLogger = create_logger_class("DEBUG")
ErrorLogger = create_logger_class("ERROR")

# DebugLogger is ErrorLogger -> False: they are two different classes.

# Usage: create an instance by calling the class (like any class).
debug = DebugLogger()
debug.save("mydata")  # Prints: [DEBUG] Called save with args: ('mydata',)
debug.send("msg")     # Prints: [DEBUG] Called send with args: ('msg',)

# The other class has its own label:
error = ErrorLogger()
error.delete(1, 2)    # Prints: [ERROR] Called delete with args: (1, 2)


# =============================================================================
# STEP-BY-STEP: what happens on  debug.save("mydata")
# =============================================================================
# 1. Python looks for `save` on the instance, then on the class -> not found.
# 2. Because the lookup failed, Python calls  debug.__getattr__("save").
# 3. __getattr__ builds the inner function `method` and returns it.
# 4. Python calls  method("mydata")  -> args == ("mydata",).
# 5. method calls self.log(...), which prints the final line.


# =============================================================================
# THINGS TO KNOW (limitations / gotchas)
# =============================================================================
# * ANY name works, including typos:  debug.svae("x")  logs happily instead of
#   raising AttributeError. Handy for demos, risky in real code.
# * `method` accepts only positional args. debug.save(key=1) raises TypeError.
#   Use  def method(*args, **kwargs)  to accept keyword arguments too.
# * The generated method returns None (it only prints). Return something from
#   `method` if callers need a result.
# * Never read a missing attribute of self inside __getattr__ itself (for
#   example self.name before it is set); that calls __getattr__ again and
#   recurses forever. Here it is safe because __init__ sets self.name first.
# * Special methods like __len__ or __str__ are looked up on the CLASS, so
#   __getattr__ does not intercept len(debug) or str(debug).
#
# Alternative: the same result can be produced with type(), the built-in that
# creates classes dynamically:
#   Logger = type("Logger", (), {"__init__": ..., "log": ..., ...})
