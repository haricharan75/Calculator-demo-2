import unittest
from calculator import calculate


class TestCalculator(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(calculate(10, "+", 5), 15)

    def test_subtraction(self):
        self.assertEqual(calculate(10, "-", 5), 5)

    def test_multiplication(self):
        self.assertEqual(calculate(10, "*", 5), 50)

    def test_division(self):
        self.assertEqual(calculate(10, "/", 5), 2)

    def test_division_by_zero(self):
        self.assertEqual(
            calculate(10, "/", 0),
            "Error! Division by zero."
        )

    def test_invalid_operator(self):
        self.assertEqual(
            calculate(10, "%", 5),
            "Invalid operator."
        )


if __name__ == "__main__":
    unittest.main()