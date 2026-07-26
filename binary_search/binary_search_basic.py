def binary_search(nums,target):
    left = 0
    right = len(nums) - 1
    while left <= right:
        mid = (right - left) // 2 + left
        if nums[mid] < target:
            left = mid + 1
        elif nums[mid] > target:
            right = mid - 1
        elif nums[mid] == target:
            return mid
    return -1
print(binary_search([1, 2, 3], 3))
