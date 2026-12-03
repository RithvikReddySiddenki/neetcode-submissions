class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1
        cur = float('inf')
        while left <= right:  
            mid = (left + right) // 2 
            if (nums[mid] < cur):
                cur = nums[mid]
            if nums[left] <= nums[mid]:
                cur = min(cur, nums[left])
                left = mid + 1
            else:
                right = mid - 1
        return cur   