def reverse_in_place(nums):
    first = 0
    last = len(nums) - 1

    while first < last:
        nums[first], nums[last] = nums[last], nums[first]

        first += 1
        last -= 1

    return nums


print(reverse_in_place([1, 2, 3, 4, 5]))