class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        ans = []
        current = []
        s = 0
        candidates.sort()
        def backtracking(i, s):
            if s == target:
                ans.append(current[:])
                return
            elif i == len(candidates) or s > target:
                return 
            current.append(candidates[i])
            s += candidates[i]
            backtracking(i + 1, s)
            s -= candidates[i]
            current.pop()
            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                i += 1
            backtracking(i + 1, s)
        backtracking(0,0)
        return ans
