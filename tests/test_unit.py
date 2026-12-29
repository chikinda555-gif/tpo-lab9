import unittest
from calculator import Calculator


class CalculatorTests(unittest.TestCase):
    def setUp(self):
        self.calc = Calculator()

    def test_arithmetic(self):
        cases = [
            ("add", 2, 3, 5), ("add", -2, 3, 1),
            ("subtract", 5, 3, 2), ("subtract", 0, 3, -3),
            ("multiply", 4, 3, 12), ("multiply", 0, 7, 0),
            ("divide", 8, 2, 4), ("divide", -9, 3, -3),
        ]
        for method, a, b, expected in cases:
            with self.subTest(method=method, a=a, b=b):
                self.assertEqual(getattr(self.calc, method)(a, b), expected)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            self.calc.divide(4, 0)

    def test_prime_numbers(self):
        for value, expected in [(0, False), (1, False), (2, True), (7, True), (9, False), (25, False), (-3, False), (2.5, False)]:
            with self.subTest(value=value):
                self.assertEqual(self.calc.is_prime_number(value), expected)


if __name__ == "__main__":
    unittest.main()
