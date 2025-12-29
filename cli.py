#!/usr/bin/env python3
"""
Command-line interface entry point for the code evaluator.
This is a convenience wrapper that calls the actual CLI implementation.
"""
import sys
from src.interfaces.cli import main

if __name__ == "__main__":
    sys.exit(main())
