#!/usr/bin/python3
import sys


def factorial(n):
    if n < 0:
        raise ValueError("Factorial requires a non-negative integer.")

    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <number>")
        sys.exit(1)

    try:
        f = factorial(int(sys.argv[1]))
        print(f)
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except RecursionError:
        print("Error: Number is too large for recursive calculation.")
        sys.exit(1)
