def fibonacci(n):
    """Return the first n Fibonacci numbers."""
    sequence = [0, 1]

    if n == 1:
        return [0]
    elif n < 1:
        return []

    for index in range(2, n):
        next_number = sequence[-1] + sequence[-2]
        sequence += [next_number]

    return sequence


if __name__ == "__main__":
    print(fibonacci(8))  # [0, 1, 1, 2, 3, 5, 8, 13]