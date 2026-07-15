def is_prime(number):
    """Return True if number is prime."""
    if number < 2:
        return False

    for divisor in range(2, number):
        if number % divisor == 0:
            return False

    return True


if __name__ == "__main__":
    print(is_prime(9))   # False
    print(is_prime(11))  # True
