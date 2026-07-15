def longest_common_prefix(words):
    """Return the longest prefix shared by every word."""
    lowercase_words = []
    common_prefix = ""

    if len(words) == 0:
        return common_prefix

    for word in words:
        lowercase_words.append(word.lower())

    for index in range(len(lowercase_words[0])):
        for word in lowercase_words:
            if index >= len(word) or lowercase_words[0][index] != word[index]:
                return common_prefix

        common_prefix += lowercase_words[0][index]

    return common_prefix


if __name__ == "__main__":
    print(longest_common_prefix(["Flower", "flow", "flight"]))  # fl