def fibonacci(n, memo=None):
    """Return the nth Fibonacci number using top-down memoization.

    Uses memo=None to avoid a mutable default dictionary across calls.
    Raises ValueError for negative inputs. Note: very large values of n
    may exceed Python's recursion limit.
    """
    if n < 0:
        raise ValueError("n must be a non-negative integer")

    if memo is None:
        memo = {}

    if n in memo:
        return memo[n]

    if n <= 1:
        return n

    memo[n] = fibonacci(n - 1, memo) + fibonacci(n - 2, memo)
    return memo[n]


if __name__ == "__main__":
    try:
        n = int(input("Enter a non-negative integer: "))
        print(f"Fibonacci number: {fibonacci(n)}")
    except ValueError as error:
        print(f"Invalid input: {error}")
    except RecursionError:
        print("Input is too large for recursive memoization.")
