class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        visited = set()
        def backtracking(i, j):
            count = 1
            if i + 1 < len(grid) and grid[i + 1][j] == 1 and (i + 1, j) not in visited:
                visited.add((i + 1, j))
                count += backtracking(i+1, j)
            if j + 1 < len(grid[0]) and grid[i][j + 1] == 1 and (i, j + 1) not in visited:
                visited.add((i, j + 1))
                count += backtracking(i, j + 1)
            if i - 1 >= 0 and grid[i - 1][j] == 1 and (i - 1, j) not in visited:
                visited.add((i - 1, j))
                count += backtracking(i - 1, j)
            if j -1 >= 0 and grid[i][j - 1] == 1 and (i, j - 1) not in visited:
                visited.add((i, j - 1))
                count += backtracking(i, j - 1)
            return count
        max_count = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1 and (i, j) not in visited:
                    visited.add((i, j))
                    max_count = max(backtracking(i,j), max_count)
        return max_count