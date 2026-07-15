def matrix_addition(a, b):
    """Add two rectangular matrices with matching dimensions."""
    if not a or not b:
        return "Invalid dimensions"

    if len(a) != len(b):
        return "Invalid dimensions"

    columns = len(a[0])

    if columns == 0:
        return "Invalid dimensions"

    for row in a:
        if len(row) != columns:
            return "Invalid dimensions"

    for row in b:
        if len(row) != columns:
            return "Invalid dimensions"

    result = []

    for row in range(len(a)):
        new_row = []

        for column in range(columns):
            new_row.append(a[row][column] + b[row][column])

        result.append(new_row)

    return result


if __name__ == "__main__":
    first = [[1, 2], [3, 4], [15, 20]]
    second = [[5, 6], [7, 8], [9, 10]]
    print(matrix_addition(first, second))