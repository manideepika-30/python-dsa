class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        l=0
        visited=set()
        for r in range(len(nums)):
            if nums[r] in visited:
                return True
            visited.add(nums[r])
            if r-l>=k:
                visited.remove(nums[l])
                l+=1
        return False