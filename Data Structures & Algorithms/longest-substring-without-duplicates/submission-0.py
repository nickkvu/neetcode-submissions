class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        window = set()
        res = 0;

        for r in range(len(s)) : 
            while s[r] in window : 
                window.remove(s[l])
                l += 1
            else : 
                window.add(s[r])
                if (r - l) + 1 > res :
                    res = (r - l) + 1
        
        return res
