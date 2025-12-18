import unittest
import math

import circle
import rectangle
import square
import triangle

class CircleTestCase(unittest.TestCase):
    def test_zero_radius_area(self):
        res = circle.area(0)
        self.assertEqual(res, 0)

    def test_positive_int_radius_area(self):
        res = circle.area(2)
        self.assertEqual(res, math.pi * 2 * 2)

    def test_positive_float_radius_area(self):
        res = circle.area(2.4)
        self.assertEqual(res, math.pi * 2.4 * 2.4)

    def test_negative_int_radius_area(self):
        res = circle.area(-2)
        self.assertEqual(res, math.pi * (-2) * (-2))

    def test_negative_float_radius_area(self):
        res = circle.area(-2.4)
        self.assertEqual(res, math.pi * (-2.4) * (-2.4))

    def test_zero_radius_perimeter(self):
        res = circle.perimeter(0)
        self.assertEqual(res, 0)

    def test_positive_int_radius_perimeter(self):
        res = circle.perimeter(2)
        self.assertEqual(res, 2 * math.pi * 2)

    def test_positive_float_radius_perimeter(self):
        res = circle.perimeter(2.4)
        self.assertEqual(res, 2 * math.pi * 2.4)

    def test_negative_int_radius_perimeter(self):
        res = circle.perimeter(-2)
        self.assertEqual(res, 2 * math.pi * (-2))

    def test_negative_float_radius_perimeter(self):
        res = circle.perimeter(-2.4)
        self.assertEqual(res, 2 * math.pi * (-2.4))


class RectangleTestCase(unittest.TestCase):
    def test_zero_side_area(self):
        res = rectangle.area(0, 5)
        self.assertEqual(res, 0)
        res = rectangle.area(5, 0)
        self.assertEqual(res, 0)

    def test_positive_int_sides_area(self):
        res = rectangle.area(2, 4)
        self.assertEqual(res, 8)

    def test_positive_float_sides_area(self):
        res = rectangle.area(2.4, 4.2)
        self.assertEqual(res, 2.4 * 4.2)

    def test_positive_float_and_int_sides_area(self):
        res = rectangle.area(2.4, 4)
        self.assertEqual(res, 2.4 * 4)
        res = rectangle.area(2, 4.2)
        self.assertEqual(res, 2 * 4.2)

    def test_negative_sides_area(self):
        res = rectangle.area(-2, 4)
        self.assertEqual(res, -8)

    def test_both_negative_sides_area(self):
        res = rectangle.area(-2, -4)
        self.assertEqual(res, 8)

    def test_negative_float_sides_area(self):
        res = rectangle.area(-2.4, 4.2)
        self.assertEqual(res, -2.4 * 4.2)

    def test_zero_side_perimeter(self):
        res = rectangle.perimeter(0, 5)
        self.assertEqual(res, 10)
        res = rectangle.perimeter(5, 0)
        self.assertEqual(res, 10)

    def test_positive_int_sides_perimeter(self):
        res = rectangle.perimeter(2, 4)
        self.assertEqual(res, 12)

    def test_positive_int_and_float_sides_perimeter(self):
        res = rectangle.perimeter(2.4, 4)
        self.assertEqual(res, 2 * 2.4 + 2 * 4)
        res = rectangle.perimeter(2, 4.2)
        self.assertEqual(res, 2 * 2 + 2 * 4.2)

    def test_negative_sides_perimeter(self):
        res = rectangle.perimeter(-2, 4)
        self.assertEqual(res, 2 * (-2) + 2 * 4)

    def test_both_negative_sides_perimeter(self):
        res = rectangle.perimeter(-2, -4)
        self.assertEqual(res, 2 * (-2) + 2 * (-4))

    def test_negative_float_sides_perimeter(self):
        res = rectangle.perimeter(-2.4, 4.2)
        self.assertEqual(res, 2 * (-2.4) + 2 * 4.2)


class SquareTestCase(unittest.TestCase):
    def test_zero_side_area(self):
        res = square.area(0)
        self.assertEqual(res, 0)

    def test_positive_int_side_area(self):
        res = square.area(4)
        self.assertEqual(res, 16)

    def test_positive_float_side_area(self):
        res = square.area(2.4)
        self.assertEqual(res, 2.4 * 2.4)

    def test_negative_int_side_area(self):
        res = square.area(-4)
        self.assertEqual(res, (-4) * (-4))

    def test_negative_float_side_area(self):
        res = square.area(-2.4)
        self.assertEqual(res, (-2.4) * (-2.4))

    def test_zero_side_perimeter(self):
        res = square.perimeter(0)
        self.assertEqual(res, 0)

    def test_positive_int_side_perimeter(self):
        res = square.perimeter(4)
        self.assertEqual(res, 16)

    def test_positive_float_side_perimeter(self):
        res = square.perimeter(2.4)
        self.assertEqual(res, 4 * 2.4)

    def test_negative_int_side_perimeter(self):
        res = square.perimeter(-4)
        self.assertEqual(res, 4 * (-4))

    def test_negative_float_side_perimeter(self):
        res = square.perimeter(-2.4)
        self.assertEqual(res, 4 * (-2.4))


class TriangleTestCase(unittest.TestCase):
    def test_zero_values_area(self):
        res = triangle.area(0, 5)
        self.assertEqual(res, 0)
        res = triangle.area(5, 0)
        self.assertEqual(res, 0)

    def test_positive_int_sides_area(self):
        res = triangle.area(2, 4)
        self.assertEqual(res, 2 * 4 / 2)

    def test_positive_float_sides_area(self):
        res = triangle.area(2.4, 4.2)
        self.assertEqual(res, 2.4 * 4.2 / 2)

    def test_positive_float_and_int_sides_area(self):
        res = triangle.area(2.4, 4)
        self.assertEqual(res, 2.4 * 4 / 2)
        res = triangle.area(2, 4.2)
        self.assertEqual(res, 2 * 4.2 / 2)

    def test_negative_values_area(self):
        res = triangle.area(-2, 4)
        self.assertEqual(res, -2 * 4 / 2)
        res = triangle.area(2, -4)
        self.assertEqual(res, 2 * (-4) / 2)

    def test_both_negative_values_area(self):
        res = triangle.area(-2, -4)
        self.assertEqual(res, (-2) * (-4) / 2)

    def test_positive_int_sides_perimeter(self):
        res = triangle.perimeter(2, 4, 6)
        self.assertEqual(res, 12)

    def test_positive_float_sides_perimeter(self):
        res = triangle.perimeter(2.4, 4.2, 1.1)
        self.assertEqual(res, 2.4 + 4.2 + 1.1)

    def test_positive_mixed_sides_perimeter(self):
        res = triangle.perimeter(2.4, 4, 6)
        self.assertEqual(res, 2.4 + 4 + 6)
        res = triangle.perimeter(2, 4.2, 6)
        self.assertEqual(res, 2 + 4.2 + 6)

    def test_negative_sides_perimeter(self):
        res = triangle.perimeter(-2, 4, 6)
        self.assertEqual(res, -2 + 4 + 6)

    def test_both_negative_sides_perimeter(self):
        res = triangle.perimeter(-2, -4, 6)
        self.assertEqual(res, -2 + -4 + 6)

    def test_negative_float_sides_perimeter(self):
        res = triangle.perimeter(-2.4, 4.2, 1.1)
        self.assertEqual(res, -2.4 + 4.2 + 1.1)


if __name__ == "__main__":
    unittest.main()