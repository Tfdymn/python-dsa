def missing_number(nums):
    """Return the missing number from the range 0 to len(nums)."""
    values = set(nums)

    for number in range(len(nums) + 1):
        if number not in values:
            return number


if __name__ == "__main__":
    print(missing_number([3, 0, 1]))  # 2
    print(missing_number([]))         # 0