class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        l = 0
        r = 0
        maxLength = 0
        if len(s) == 0:
            return 0
        while r < len(s):
            char = s[r]
            if char not in seen:
                seen.add(char)
                maxLength = max(maxLength,r-l+1)
                r +=1
            else:
                while char in seen:
                    seen.remove(s[l])
                    l +=1
        return maxLength

        

        