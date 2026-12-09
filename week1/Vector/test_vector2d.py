import unittest
from vector2d import Vector2D

class TestVector2D(unittest.TestCase):
    def test_add(self):
        self.assertEqual(Vector2D(1, 2) + Vector2D(3, 4), Vector2D(4, 6))

    def test_scalar_multiply_both_orders(self):
        self.assertEqual(Vector2D(1, 2) * 3, Vector2D(3, 6))
        self.assertEqual(3 * Vector2D(1, 2), Vector2D(3, 6))

    def test_equality(self):
        self.assertTrue(Vector2D(1, 2) == Vector2D(1, 2))
        self.assertFalse(Vector2D(1, 2) == Vector2D(2, 1))
        self.assertFalse(Vector2D(1, 2) == (1, 2))      # different type is not equal

    def test_dot_and_length(self):
        self.assertEqual(Vector2D(1, 2) @ Vector2D(3, 4), 11)
        self.assertAlmostEqual(abs(Vector2D(3, 4)), 5.0)

    def test_bad_operand_raises(self):
        with self.assertRaises(TypeError):
            Vector2D(1, 2) + 5

if __name__ == "__main__":
    unittest.main()