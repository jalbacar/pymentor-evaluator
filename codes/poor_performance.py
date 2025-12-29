"""
Example Python file with good practices but poor performance
"""
from typing import List


def calculate_sum(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b


def process_data(data: List[int]) -> List[int]:
    """Process list of integers."""
    # Inefficient O(n^2) algorithm
    result = []
    for i in range(len(data)):
        for j in range(len(data)):
            if i == j:
                result.append(data[i] * data[j])
    return result


def fibonacci(n: int) -> int:
    """Calculate Fibonacci number (inefficient recursive version)."""
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)


def main():
    """Main function."""
    # Large data set that will cause performance issues
    data = list(range(1000))
    processed = process_data(data)
    print(f"Processed data: {len(processed)} items")


if __name__ == "__main__":
    main()
