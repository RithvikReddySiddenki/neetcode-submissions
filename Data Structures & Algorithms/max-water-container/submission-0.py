class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_v = 0
        left = 0
        right = len(heights) - 1
        while left < right:
            h = min(heights[left], heights[right])
            cur = (right - left) * h
            if cur > max_v:
                max_v = cur
            if h == heights[right]:
                right -= 1
            else:
                left += 1
        return max_v
            
            
        