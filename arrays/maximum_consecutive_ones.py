def maximum_consecutive_ones(nums):
    """Return the longest consecutive run of 1s."""
    current = 0
    maximum = 0

    for number in nums:
        if number == 1:
            current += 1
            if current > maximum:
                maximum = current
        else:
            current = 0

    return maximum


if __name__ == "__main__":
    print(maximum_consecutive_ones([1, 1, 0, 1, 1, 1]))  # 3