def first_unique_character(text):
    """Return the index of the first character appearing exactly once."""
    frequency = {}

    for character in text:
        if character in frequency:
            frequency[character] += 1
        else:
            frequency[character] = 1

    for index in range(len(text)):
        if frequency[text[index]] == 1:
            return index

    return -1


if __name__ == "__main__":
    print(first_unique_character("leetcode"))      # 0
    print(first_unique_character("loveleetcode"))  # 2