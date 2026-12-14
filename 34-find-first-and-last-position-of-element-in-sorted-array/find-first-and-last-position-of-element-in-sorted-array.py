class Solution(object):
    def searchRange(self, nums, target):

        l = 0
        r = len(nums)-1
        f = -1
        _l = -1

        # Find first occurrence
        while l <= r:
            m = (l+r) // 2

            if nums[m] == target:
                f = m
                r = m-1
            elif nums[m] < target:
                l = m+1
            else:
                r = m-1

        # Find last occurrence
        l = 0
        r = len(nums)-1

        while l <= r:
            m = (l+r) // 2

            if nums[m] == target:
                _l = m
                l = m+1
            elif nums[m] < target:
                l = m+1
            else:
                r = m-1

        return [f, _l]