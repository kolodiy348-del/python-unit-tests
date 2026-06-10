import unittest
from math_functions import my_function


class TestMathFunctions(unittest.TestCase):

    def test_positive_numbers(self):
        self.assertEqual(my_function(2, 3), 5)

    def test_negative_numbers(self):
        self.assertEqual(my_function(-2, -3), -5)


if __name__ == "__main__":
    unittest.main()