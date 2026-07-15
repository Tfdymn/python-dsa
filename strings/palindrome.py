def is_palindrome(text):
    """Check a palindrome while ignoring spaces and letter case."""
    cleaned = ""

    for character in text.lower():
        if not character.isspace():
            cleaned += character

    reversed_text = ""

    for index in range(len(cleaned) - 1, -1, -1):
        reversed_text += cleaned[index]

    return reversed_text == cleaned


if __name__ == "__main__":
    print(is_palindrome("Never odd or even"))  # True
    print(is_palindrome("Python"))             # False