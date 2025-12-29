"""
Example Python file with poor coding practices
"""

def calculate_sum(a, b):
    # No type hints
    # Poor variable names
    x = a
    y = b
    result = x + y
    return result


def process_data(data):
    # Too broad exception
    try:
        processed = [d * 2 for d in data]
    except:
        processed = []
    return processed


# Unused imports
import os
import sys


# Inconsistent formatting
def print_message( msg ):
    print( msg )


# Global state
counter = 0


def increment_counter():
    global counter
    counter += 1


# Not following PEP8 (long line)
long_string = "This is a very long string that exceeds the recommended 79 characters per line and should be broken up for better readability."
