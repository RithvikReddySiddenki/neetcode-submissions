class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for index, num in enumerate(nums):
            need = target - num
            if need in seen:
                return [seen[need], index]
            else:
                seen[num] = index
        return [0,0]


            # seen[key] = value key = 



        
        