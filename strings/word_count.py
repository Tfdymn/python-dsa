def word_count(text):
    """Return a dictionary containing each word and its frequency."""
    words = text.lower().split()
    frequency = {}

    for word in words:
        if word in frequency:
            frequency[word] += 1
        else:
            frequency[word] = 1

    return frequency


if __name__ == "__main__":
    print(word_count("I love Python and Python loves me"))