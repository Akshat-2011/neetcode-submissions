from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_count = Counter(s1)
        window_size = len(s1)
        l = 0 
        r = window_size - 1
        while r < len(s2):
            wind_count = Counter(s2[l:r+1])
            if wind_count == s1_count:
                return True
            l +=1
            r += 1
        return False
        