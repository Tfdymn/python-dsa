def product_except_self(nums):
    """
    Return a list where each position contains the product of all
    other elements.

    Time: O(n^2)
    Extra space: O(n) for the result
    """
    result = []

    for i in range(len(nums)):
        product = 1

        for j in range(len(nums)):
            if i != j:
                product *= nums[j]

        result.append(product)

    return result


if __name__ == "__main__":
    print(product_except_self([1, 2, 3, 4]))  # [24, 12, 8, 6]