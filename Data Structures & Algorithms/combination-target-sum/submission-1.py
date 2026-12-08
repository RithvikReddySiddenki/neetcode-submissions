class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans = []
        current = []
        s = 0
        def backtracking(i, s):
            if i == len(nums) or s > target:
                return 
            elif i < len(nums) and s == target:
                ans.append(current[:])
                return 
            current.append(nums[i])
            s += nums[i]
            backtracking(i, s)
            current.pop()
            s -= nums[i]
            backtracking(i + 1, s)
        
        backtracking(0, 0)
        return ans