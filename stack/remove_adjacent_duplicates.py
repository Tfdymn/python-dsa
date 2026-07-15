def remove_adjacent_duplicates(text):
    """Repeatedly remove equal adjacent characters."""
    stack = []
    result = ""

    for character in text:
        if stack != [] and stack[-1] == character:
            stack.pop()
        else:
            stack.append(character)

    for character in stack:
        result += character

    return result


if __name__ == "__main__":
    print(remove_adjacent_duplicates("abbaca"))  # ca
    print(remove_adjacent_duplicates("azxxzy"))  # ay