def two_sum(nums, target):
    """Return the indices of two numbers whose sum equals target."""
    seen = {}

    for index in range(len(nums)):
        needed = target - nums[index]

        if needed in seen:
            return [seen[needed], index]
        else:
            seen[nums[index]] = index

    return None


if __name__ == "__main__":
    print(two_sum([2, 7, 11, 15], 9))  # [0, 1]
    print(two_sum([3, 3], 6))          # [0, 1]