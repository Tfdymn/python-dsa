class Solution(object):
    def move_zeroes(self, nums):
        first = 0

        for second in range(len(nums)):
            if nums[second] != 0:
                if first != second:
                    nums[first], nums[second] = nums[second], nums[first]

                first += 1