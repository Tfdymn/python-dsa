def majority_element(nums):
    """Return the element occurring more than len(nums) / 2 times."""
    frequency = {}

    for number in nums:
        if number in frequency:
            frequency[number] += 1
        else:
            frequency[number] = 1

        if frequency[number] > len(nums) / 2:
            return number

    return None


if __name__ == "__main__":
    print(majority_element([2, 2, 1, 1, 1, 2, 2]))  # 2