class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        right = 0
        m = {}
        max_v = 0
        best = 0
        while right < len(s):
            if s[right] in m:
                m[s[right]] += 1
            else:
                m[s[right]] = 1
            best = max(m.values())
            if right - left + 1 - best > k:
                m[s[left]] -= 1
                left += 1
            else:
                max_v = max(max_v, right - left + 1)
            right += 1
        return max_v

        