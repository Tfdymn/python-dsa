def reverse_string(text):
    """Return the reversed form of a string."""
    reversed_text = ""

    for index in range(len(text) - 1, -1, -1):
        reversed_text += text[index]

    return reversed_text


if __name__ == "__main__":
    print(reverse_string("hello"))  # olleh