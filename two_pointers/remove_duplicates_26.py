class Solution(object):
    def removeDuplicates(self, nums):
        if not nums:
            return 0

        first = 0

        for second in range(len(nums)):
            if nums[first] != nums[second]:
                first += 1

                if first != second:
                    nums[first] = nums[second]

        return first + 1