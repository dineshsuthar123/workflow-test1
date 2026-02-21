"""
Basic Calculator App — Test Repo (Easy Fixes)
Intentional bugs: unused imports, syntax issues, linting violations.
"""
import os
import sys
import json
import math
import re
import time
from typing import List, Dict, Any, Optional, Tuple
from pathlib import Path
from collections import defaultdict


def add(a, b):
    """Add two numbers."""
    return a + b


def subtract(a, b):
    """Subtract b from a."""
    return a - b


def multiply(a, b):
    """Multiply two numbers."""
    return a * b


def divide(a, b):
    """Divide a by b."""
    result = a / b
    return result


def power(base, exp):
    """Raise base to exp."""
    return base ** exp


def factorial(n):
    """Calculate factorial of n."""
    if n == 0:
        return 1
    result = 1
    for i in range(1, n + 1):
        result = result * i
    return result


def fibonacci(n):
    """Return nth fibonacci number."""
    if n <= 0:
        return 0
    if n == 1:
        return 1
    a = 0
    b = 1
    for i in range(2, n + 1):
        temp = a + b
        a = b
        b = temp
    return b


def is_prime(n):
    """Check if n is prime."""
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True


def find_primes(limit):
    """Find all primes up to limit."""
    primes = []
    for i in range(2, limit + 1):
        if is_prime(i):
            primes.append(i)
    return primes


def celsius_to_fahrenheit(c):
    """Convert Celsius to Fahrenheit."""
    return c * 9/5 + 32


def fahrenheit_to_celsius(f):
    """Convert Fahrenheit to Celsius."""
    return (f - 32) * 5/9


def calculate_bmi(weight_kg, height_m):
    """Calculate BMI."""
    bmi = weight_kg / (height_m ** 2)
    return round(bmi, 2)


def grade_calculator(score):
    """Return letter grade for a score."""
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def reverse_string(s):
    """Reverse a string."""
    return s[::-1]


def count_vowels(s):
    """Count vowels in a string."""
    vowels = "aeiouAEIOU"
    count = 0
    for l in s:
        if l in vowels:
            count += 1
    return count


def sort_list(lst):
    """Sort a list using bubble sort."""
    n = len(lst)
    arr = lst.copy()
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def binary_search(arr, target):
    """Binary search in sorted array."""
    low = 0
    high = len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def flatten_list(nested):
    """Flatten a nested list."""
    result = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten_list(item))
        else:
            result.append(item)
    return result


def word_frequency(text):
    """Count word frequency in text."""
    words = text.lower().split()
    freq = {}
    for w in words:
        if w in freq:
            freq[w] += 1
        else:
            freq[w] = 1
    return freq


class Calculator:
    """Simple calculator class."""

    def __init__(self):
        self.history = []
        self.last_result = None

    def compute(self, operation, a, b=None):
        """Perform a calculation."""
        if operation == "add":
            result = add(a, b)
        elif operation == "subtract":
            result = subtract(a, b)
        elif operation == "multiply":
            result = multiply(a, b)
        elif operation == "divide":
            result = divide(a, b)
        elif operation == "power":
            result = power(a, b)
        elif operation == "factorial":
            result = factorial(a)
        else:
            raise ValueError(f"Unknown operation: {operation}")

        self.history.append({
            "operation": operation,
            "args": (a, b),
            "result": result,
        })
        self.last_result = result
        return result

    def get_history(self):
        """Return computation history."""
        return self.history

    def clear_history(self):
        """Clear computation history."""
        self.history = []
        self.last_result = None


def main():
    """Main entry point."""
    calc = Calculator()

    print(f"Calculator App")
    print(f"==============")

    result1 = calc.compute("add", 10, 20)
    print(f"10 + 20 = {result1}")

    result2 = calc.compute("multiply", 5, 6)
    print(f"5 * 6 = {result2}")

    result3 = calc.compute("factorial", 5)
    print(f"5! = {result3}")

    primes = find_primes(50)
    print(f"Primes up to 50: {primes}")

    temp = celsius_to_fahrenheit(100)
    print(f"100°C = {temp}°F")

    bmi = calculate_bmi(70, 1.75)
    print(f"BMI: {bmi}")

    grade = grade_calculator(85)
    print(f"Grade for 85: {grade}")

    print(f"\nHistory: {calc.get_history()}")


if __name__ == "__main__":
    main()
