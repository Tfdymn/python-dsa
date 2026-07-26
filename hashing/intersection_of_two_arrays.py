class Solution(object):
    def intersection(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        nums1 = set(nums1)
        nums2 = set(nums2)
        result = []
        if len(nums1) < len(nums2):
            check1 = nums1
            check2 = nums2
        else:
            check1 = nums2
            check2 = nums1
        for i in check1:
            if i in check2:
                result.append(i)
        return result