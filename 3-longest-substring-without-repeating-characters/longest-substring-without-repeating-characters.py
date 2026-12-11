class Solution:
    def lengthOfLongestSubstring(self, s):
        l=0
        visited=set()
        res=0
        for r in range(len(s)):
            while s[r] in visited:
                visited.remove(s[l])
                l+=1
            visited.add(s[r])
            res=max(res,len(visited))
        return res