"""
Example Python file with good practices and performance
"""
from typing import List
import numpy as np


def calculate_sum(a: int, b: int) -> int:
    """Add two integers and return the result.
    
    Args:
        a: First integer
        b: Second integer
    
    Returns:
        Sum of a and b
    """
    return a + b


def process_data(data: List[int]) -> List[int]:
    """Process list of integers efficiently.
    
    Args:
        data: List of integers to process
    
    Returns:
        Processed list where each element is squared
    """
    # Efficient vectorized operation
    return np.square(data)


def fibonacci(n: int) -> int:
    """Calculate Fibonacci number efficiently.
    
    Args:
        n: Index of Fibonacci number
    
    Returns:
        nth Fibonacci number
    """
    # Efficient iterative version
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def main():
    """Main function with example usage."""
    data = list(range(1000))
    processed = process_data(data)
    print(f"Processed data: {len(processed)} items")


if __name__ == "__main__":
    main()
