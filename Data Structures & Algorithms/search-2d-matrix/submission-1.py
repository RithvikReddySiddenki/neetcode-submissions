class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ind = -1
        for i in range(len(matrix)):
            if target <= matrix[i][len(matrix[0]) - 1]:
                ind = i
                break
        if ind == -1:
            return False
        left = 0
        right = len(matrix[0]) - 1
        while left <= right:
            mid = (left + right) // 2
            if matrix[ind][mid] == target:
                return True
            if matrix[ind][mid] > target:
                right = mid - 1
            else:
                left = mid + 1
        return False