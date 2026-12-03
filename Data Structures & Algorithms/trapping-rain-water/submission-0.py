class Solution:
    def trap(self, height: List[int]) -> int:
        left = 0
        right = len(height) - 1
        max_l = 0
        max_r = 0
        ans = 0
        while left < right:
            if height[left] < max_l:
                ans += max_l - height[left]
            if height[right] < max_r:
                ans += max_r - height[right]
            max_l = max(max_l, height[left])
            max_r = max(max_r, height[right])
            if max_l < max_r:
                left += 1
            else:
                right -= 1
        return ans
            


