class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        m = {}
        for char in s1:
            if char not in m:
                m[char] = 1
            else:
                m[char] += 1
        i = 0
        while i < len(s2) - len(s1) + 1:
            c = {}
            for j in range(i, len(s1) + i):
                if s2[j] not in c:
                    c[s2[j]] = 1
                else:
                    c[s2[j]] += 1
            if m == c:
                return True
            i += 1
        return False
