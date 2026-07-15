def remove_duplicates(nums):
    """Remove duplicates while preserving the original order."""
    seen = set()
    result = []

    for number in nums:
        if number not in seen:
            seen.add(number)
            result.append(number)

    return result


if __name__ == "__main__":
    print(remove_duplicates([1, 2, 2, 3, 1, 4]))  # [1, 2, 3, 4]

# Optimized after learning sets.