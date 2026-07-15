def valid_anagram(first, second):
    """Return True if both strings contain the same characters and counts."""
    first = first.lower()
    second = second.lower()

    if len(first) != len(second):
        return False

    frequency_first = {}
    frequency_second = {}

    for character in first:
        if character in frequency_first:
            frequency_first[character] += 1
        else:
            frequency_first[character] = 1

    for character in second:
        if character in frequency_second:
            frequency_second[character] += 1
        else:
            frequency_second[character] = 1

    return frequency_first == frequency_second


if __name__ == "__main__":
    print(valid_anagram("anagram", "nagaram"))  # True
    print(valid_anagram("aacc", "ccac"))        # False