class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left_p = [0] * len(nums)
        right_p = [0] * len(nums)
        current = 1
        for i in range(len(nums)):
            left_p[i] = current
            current = current * nums[i]
        current = 1
        for i in range(len(nums) - 1, -1, -1):
            right_p[i] = current
            current = current * nums[i]
        ans = [0] * len(nums)
        for i in range(len(nums)):
            ans[i] = left_p[i] * right_p[i]
        return ans
        