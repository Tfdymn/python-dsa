def valid_parentheses(text):
    """Return True when all brackets are correctly balanced."""
    stack = []
    pairs = {
        ")": "(",
        "}": "{",
        "]": "[",
    }

    for bracket in text:
        if bracket in "({[":
            stack.append(bracket)
        elif not stack or stack[-1] != pairs[bracket]:
            return False
        else:
            stack.pop()

    return not stack


if __name__ == "__main__":
    print(valid_parentheses("()[]{}"))  # True
    print(valid_parentheses("([)]"))    # False
