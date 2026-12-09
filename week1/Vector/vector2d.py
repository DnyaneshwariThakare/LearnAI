import math


class Vector2D:
    """A 2-dimensional vector with basic arithmetic."""

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Vector2D({self.x}, {self.y})"

    def __eq__(self, other):
        if not isinstance(other, Vector2D):
            return NotImplemented  # lets Python fall back; Vector2D(1, 2) == (1, 2) -> False
        return (self.x, self.y) == (other.x, other.y)

    def __hash__(self):
        return hash((self.x, self.y))

    def __add__(self, other):
        if not isinstance(other, Vector2D):
            return NotImplemented  # Python then raises TypeError for Vector2D + 5
        return Vector2D(self.x + other.x, self.y + other.y)

    def __mul__(self, scalar):
        if not isinstance(scalar, (int, float)):
            return NotImplemented
        return Vector2D(self.x * scalar, self.y * scalar)

    __rmul__ = __mul__  # makes 3 * Vector2D(1, 2) work too

    def __matmul__(self, other):  # the @ operator -> dot product
        if not isinstance(other, Vector2D):
            return NotImplemented
        return self.x * other.x + self.y * other.y

    def __abs__(self):  # abs(v) -> length
        return math.hypot(self.x, self.y)


if __name__ == "__main__":
    # This block runs only for `python vector2d.py`, not when the file is imported
    # (so the tests importing Vector2D don't print anything extra).
    a = Vector2D(1, 2)
    b = Vector2D(3, 4)

    print("a        =", a)               # uses __repr__
    print("b        =", b)
    print("a + b    =", a + b)           # Vector2D(4, 6)
    print("a * 3    =", a * 3)           # Vector2D(3, 6)
    print("3 * a    =", 3 * a)           # Vector2D(3, 6)  (__rmul__)
    print("a @ b    =", a @ b)           # dot product: 1*3 + 2*4 = 11
    print("abs(b)   =", abs(b))          # length: sqrt(3**2 + 4**2) = 5.0
    print("a == a   =", a == Vector2D(1, 2))   # True
    print("a == b   =", a == b)          # False
    print("a == (1, 2) =", a == (1, 2))  # False: different type

    try:
        a + 5                            # adding a number is not allowed
    except TypeError as e:
        print("a + 5   -> TypeError:", e)
