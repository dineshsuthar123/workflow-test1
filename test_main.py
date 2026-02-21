"""Tests for basic calculator and utils."""
import os
import sys
import unittest
import tempfile
import json
from pathlib import Path

# Unused imports (intentional lint targets)
from collections import defaultdict
from typing import List, Dict

sys.path.insert(0, os.path.dirname(__file__))

from main import (
    add, subtract, multiply, divide, power,
    factorial, fibonacci, is_prime, find_primes,
    celsius_to_fahrenheit, fahrenheit_to_celsius,
    calculate_bmi, grade_calculator,
    reverse_string, count_vowels, sort_list,
    binary_search, flatten_list, word_frequency,
    Calculator,
)
from utils import (
    generate_password, hash_string, encode_base64, decode_base64,
    validate_email, chunk_list, unique_elements,
    matrix_multiply, transpose_matrix, clamp, running_average,
    DataProcessor,
)


class TestArithmetic(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)

    def test_subtract(self):
        self.assertEqual(subtract(10, 3), 7)

    def test_multiply(self):
        self.assertEqual(multiply(4, 5), 20)

    def test_divide(self):
        self.assertEqual(divide(10, 2), 5)

    def test_power(self):
        self.assertEqual(power(2, 10), 1024)


class TestMath(unittest.TestCase):
    def test_factorial(self):
        self.assertEqual(factorial(0), 1)
        self.assertEqual(factorial(5), 120)

    def test_fibonacci(self):
        self.assertEqual(fibonacci(0), 0)
        self.assertEqual(fibonacci(1), 1)
        self.assertEqual(fibonacci(10), 55)

    def test_is_prime(self):
        self.assertTrue(is_prime(2))
        self.assertTrue(is_prime(17))
        self.assertFalse(is_prime(1))
        self.assertFalse(is_prime(4))

    def test_find_primes(self):
        self.assertEqual(find_primes(10), [2, 3, 5, 7])


class TestConversions(unittest.TestCase):
    def test_celsius_to_fahrenheit(self):
        self.assertEqual(celsius_to_fahrenheit(0), 32)
        self.assertEqual(celsius_to_fahrenheit(100), 212)

    def test_fahrenheit_to_celsius(self):
        self.assertAlmostEqual(fahrenheit_to_celsius(32), 0)

    def test_bmi(self):
        self.assertAlmostEqual(calculate_bmi(70, 1.75), 22.86, places=2)

    def test_grade(self):
        self.assertEqual(grade_calculator(95), "A")
        self.assertEqual(grade_calculator(55), "F")


class TestStrings(unittest.TestCase):
    def test_reverse(self):
        self.assertEqual(reverse_string("hello"), "olleh")

    def test_count_vowels(self):
        self.assertEqual(count_vowels("hello"), 2)

    def test_word_frequency(self):
        freq = word_frequency("the cat and the hat")
        self.assertEqual(freq["the"], 2)


class TestCollections(unittest.TestCase):
    def test_sort(self):
        self.assertEqual(sort_list([3, 1, 2]), [1, 2, 3])

    def test_binary_search(self):
        self.assertEqual(binary_search([1, 2, 3, 4, 5], 3), 2)
        self.assertEqual(binary_search([1, 2, 3], 4), -1)

    def test_flatten(self):
        self.assertEqual(flatten_list([1, [2, 3], [4, [5]]]), [1, 2, 3, 4, 5])

    def test_chunk(self):
        self.assertEqual(chunk_list([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]])

    def test_unique(self):
        self.assertEqual(unique_elements([1, 2, 2, 3, 1]), [1, 2, 3])


class TestUtils(unittest.TestCase):
    def test_password_length(self):
        self.assertEqual(len(generate_password(16)), 16)

    def test_hash(self):
        h = hash_string("test")
        self.assertEqual(len(h), 64)  # SHA256 hex

    def test_base64_roundtrip(self):
        original = "Hello World"
        self.assertEqual(decode_base64(encode_base64(original)), original)

    def test_email_validation(self):
        self.assertTrue(validate_email("test@example.com"))
        self.assertFalse(validate_email("invalid"))

    def test_matrix_multiply(self):
        A = [[1, 2], [3, 4]]
        B = [[5, 6], [7, 8]]
        result = matrix_multiply(A, B)
        self.assertEqual(result, [[19, 22], [43, 50]])

    def test_transpose(self):
        M = [[1, 2, 3], [4, 5, 6]]
        self.assertEqual(transpose_matrix(M), [[1, 4], [2, 5], [3, 6]])

    def test_clamp(self):
        self.assertEqual(clamp(15, 0, 10), 10)
        self.assertEqual(clamp(-5, 0, 10), 0)
        self.assertEqual(clamp(5, 0, 10), 5)

    def test_running_average(self):
        self.assertEqual(running_average([10, 20, 30]), [10.0, 15.0, 20.0])


class TestCalculator(unittest.TestCase):
    def test_compute(self):
        calc = Calculator()
        self.assertEqual(calc.compute("add", 2, 3), 5)

    def test_history(self):
        calc = Calculator()
        calc.compute("add", 1, 2)
        calc.compute("multiply", 3, 4)
        self.assertEqual(len(calc.get_history()), 2)

    def test_clear(self):
        calc = Calculator()
        calc.compute("add", 1, 1)
        calc.clear_history()
        self.assertEqual(len(calc.get_history()), 0)


class TestDataProcessor(unittest.TestCase):
    def test_filter_map(self):
        proc = DataProcessor([1, 2, 3, 4, 5])
        result = proc.filter(lambda x: x > 2).map(lambda x: x * 10).to_list()
        self.assertEqual(result, [30, 40, 50])

    def test_reduce(self):
        proc = DataProcessor([1, 2, 3, 4])
        total = proc.reduce(lambda a, b: a + b, 0)
        self.assertEqual(total, 10)


if __name__ == "__main__":
    unittest.main()
