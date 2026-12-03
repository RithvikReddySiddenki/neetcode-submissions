class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t) or not t:
            return ""
        m = {}
        for char in t:
            if char not in m:
                m[char] = 1
            else:
                m[char] += 1
        left = 0
        right = 0
        smallest = len(s) + 1
        best = ""
        current = 0
        cur = {}
        start = 0
        end = 0
        for c in m:
            cur[c] = 0
        have = 0
        need = len(m)
        while right < len(s) or have == need:
            if have == need:
                current = right - left
                if current < smallest:
                    smallest = current
                    start = left
                    end = right
                if s[left] in cur:
                    cur[s[left]] -= 1
                    if cur[s[left]] < m[s[left]]:
                        have -= 1
                left += 1
            else:
                if s[right] in cur:
                    cur[s[right]] += 1
                    if cur[s[right]] == m[s[right]]:
                        have += 1
                right += 1  
        best = s[start: end]
        return best             

