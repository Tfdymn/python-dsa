def contains_duplicate(nums):
    """Return True if any value appears more than once."""
    seen = set()

    for number in nums:
        if number in seen:
            return True
        seen.add(number)

    return False


if __name__ == "__main__":
    print(contains_duplicate([1, 2, 3, 1]))  # True
    print(contains_duplicate([1, 2, 3, 4]))  # False