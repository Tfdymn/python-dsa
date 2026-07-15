def second_largest(nums):
    """Return the second-largest distinct number."""
    if len(nums) < 2:
        raise ValueError("At least two numbers are required.")

    largest = None
    second = None

    for number in nums:
        if largest is None or number > largest:
            second = largest
            largest = number
        elif number != largest and (second is None or number > second):
            second = number

    if second is None:
        raise ValueError("At least two distinct numbers are required.")

    return second


if __name__ == "__main__":
    try:
        print(second_largest([1, 1, 2]))  # 1
    except ValueError as error:
        print(error)