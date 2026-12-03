class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        v = {}
        count = 0
        end = 0
        max_count = 0
        for index, char in enumerate(s):
            if char in v and index - count <= v[char]:
                count = index - (v[char] + 1)
            v[char] = index
            count += 1
            if count > max_count:
                max_count = count
                end = index
        return max_count



                 


        