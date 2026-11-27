from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1Count, s2Count = [0] * 26, [0] * 26
        for i in range(len(s1)):
            s1Count[ord(s1[i]) - ord('a')] += 1
            s2Count[ord(s2[i]) - ord('a')] += 1
        l = 0
        r = len(s1) - 1
        while (s1Count != s2Count):
            if r == len(s2) - 1:
                return False
            r +=1
            s2Count[ord(s2[r]) - ord('a')] += 1   # add new char
            s2Count[ord(s2[l]) - ord('a')] -= 1   # remove old char
            l += 1
        return True



        