
def two_pointers(nums,target):
    first = 0
    last = len(nums) - 1
    while first < last:
        if nums[first] + nums[last] == target:
            return [nums[first],nums[last]]
        elif nums[first] + nums[last] > target:
            last -= 1
        elif nums[first] + nums[last] < target:
            first += 1
print(two_pointers([1,2,3,4,5],6))