def rotate_right(nums, k):
    """Rotate a list to the right by k positions."""
    result = []

    if len(nums) > 0:
        k = k % len(nums)

        for index in range(len(nums) - k, len(nums)):
            result.append(nums[index])

        for index in range(len(nums) - k):
            result.append(nums[index])

        return result
    else:
        return []


if __name__ == "__main__":
    print(rotate_right([1, 2, 3, 4, 5], 6))