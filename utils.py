"""
Utility functions — Test Repo (Easy Fixes)
More unused imports, f-string issues, variable naming violations.
"""
import os
import sys
import json
import csv
import hashlib
import base64
import random
import string
import datetime
from typing import List, Dict, Any, Optional, Union, Set, Tuple
from pathlib import Path
from collections import Counter, OrderedDict
from functools import reduce


def generate_password(length=12):
    """Generate a random password."""
    chars = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(chars) for i in range(length))
    return password


def hash_string(s, algorithm="sha256"):
    """Hash a string with specified algorithm."""
    h = hashlib.new(algorithm)
    h.update(s.encode("utf-8"))
    return h.hexdigest()


def encode_base64(s):
    """Encode string to base64."""
    return base64.b64encode(s.encode("utf-8")).decode("utf-8")


def decode_base64(s):
    """Decode base64 string."""
    return base64.b64decode(s.encode("utf-8")).decode("utf-8")


def read_file(filepath):
    """Read a file and return contents."""
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
    return content


def write_file(filepath, content):
    """Write content to a file."""
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)


def list_files(directory, extension=None):
    """List files in a directory."""
    p = Path(directory)
    result = []
    for item in p.iterdir():
        if item.is_file():
            if extension is None or item.suffix == extension:
                result.append(str(item))
    return result


def merge_dicts(d1, d2):
    """Merge two dictionaries."""
    result = d1.copy()
    result.update(d2)
    return result


def chunk_list(lst, size):
    """Split list into chunks of given size."""
    chunks = []
    for i in range(0, len(lst), size):
        chunks.append(lst[i:i + size])
    return chunks


def unique_elements(lst):
    """Return unique elements preserving order."""
    seen = set()
    result = []
    for x in lst:
        if x not in seen:
            seen.add(x)
            result.append(x)
    return result


def matrix_multiply(A, B):
    """Multiply two matrices."""
    rows_A = len(A)
    cols_A = len(A[0])
    rows_B = len(B)
    cols_B = len(B[0])

    if cols_A != rows_B:
        raise ValueError(f"Cannot multiply {rows_A}x{cols_A} by {rows_B}x{cols_B}")

    result = [[0 for j in range(cols_B)] for i in range(rows_A)]
    for i in range(rows_A):
        for j in range(cols_B):
            for k in range(cols_A):
                result[i][j] += A[i][k] * B[k][j]
    return result


def transpose_matrix(M):
    """Transpose a matrix."""
    if not M:
        return []
    rows = len(M)
    cols = len(M[0])
    return [[M[i][j] for i in range(rows)] for j in range(cols)]


def validate_email(email):
    """Simple email validation."""
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def validate_phone(phone):
    """Simple phone validation."""
    import re
    pattern = r'^\+?1?\d{9,15}$'
    cleaned = phone.replace(" ", "").replace("-", "").replace("(", "").replace(")", "")
    return bool(re.match(pattern, cleaned))


def parse_csv_string(csv_string):
    """Parse a CSV string into list of dicts."""
    import io
    reader = csv.DictReader(io.StringIO(csv_string))
    return list(reader)


def format_number(n, decimals=2):
    """Format a number with thousands separator."""
    return f"{n:,.{decimals}f}"


def clamp(value, min_val, max_val):
    """Clamp a value between min and max."""
    return max(min_val, min(max_val, value))


def running_average(numbers):
    """Calculate running average of a list."""
    averages = []
    total = 0
    for i, n in enumerate(numbers, 1):
        total += n
        averages.append(total / i)
    return averages


def deep_copy_dict(d):
    """Deep copy a dictionary (simple implementation)."""
    import copy
    return copy.deepcopy(d)


class DataProcessor:
    """Process and transform data."""

    def __init__(self, data=None):
        self.data = data or []
        self.processed = False
        self.result = None

    def load(self, data):
        """Load data."""
        self.data = data
        self.processed = False
        return self

    def filter(self, predicate):
        """Filter data by predicate."""
        self.data = [x for x in self.data if predicate(x)]
        return self

    def map(self, func):
        """Map function over data."""
        self.data = [func(x) for x in self.data]
        return self

    def reduce(self, func, initial=None):
        """Reduce data to single value."""
        if initial is not None:
            self.result = reduce(func, self.data, initial)
        else:
            self.result = reduce(func, self.data)
        self.processed = True
        return self.result

    def sort(self, key=None, reverse=False):
        """Sort data."""
        self.data = sorted(self.data, key=key, reverse=reverse)
        return self

    def to_list(self):
        """Return data as list."""
        return list(self.data)


if __name__ == "__main__":
    # Quick demo
    pwd = generate_password()
    print(f"Password: {pwd}")

    h = hash_string("hello")
    print(f"SHA256 of 'hello': {h}")

    encoded = encode_base64("Hello World")
    print(f"Base64: {encoded}")

    emails = ["test@example.com", "invalid", "user@domain.co"]
    for e in emails:
        print(f"  {e}: {'valid' if validate_email(e) else 'invalid'}")

    numbers = [10, 20, 30, 40, 50]
    print(f"Running avg: {running_average(numbers)}")

    proc = DataProcessor([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    result = proc.filter(lambda x: x % 2 == 0).map(lambda x: x ** 2).to_list()
    print(f"Even squares: {result}")
