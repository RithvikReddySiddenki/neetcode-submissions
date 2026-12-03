class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        a = {} 
        length = 0
        maxi = 0
        left = 0
        for index, char in enumerate(s):
            if char not in a:
                a[char] = index
                length += 1
            else:
                if a[char] >= left:
                    length = index - left 
                    left = a[char] + 1
                    length = index - left + 1
                    a[char] = index
                else:
                    a[char] = index
                    length += 1
            if length > maxi:
                maxi = length
        return maxi


                 


        