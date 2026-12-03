class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        m = set(nums)
        max_l = 0
        for num in m:
            if num - 1 not in m:
                length = 1
                while num + length in m:
                    length += 1
                if length > max_l:
                    max_l = length
        return max_l

            

        
        