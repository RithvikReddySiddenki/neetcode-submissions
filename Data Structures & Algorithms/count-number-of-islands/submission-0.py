class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        def backtracking(i, j):
            if i + 1 < len(grid) and (i + 1, j) not in visited and grid[i+1][j] == "1":
                visited.add((i+1, j))
                backtracking(i+1,j)
            if j + 1 < len(grid[0]) and (i, j + 1) not in visited and grid[i][j + 1] == "1":
                visited.add((i, j + 1))
                backtracking(i,j + 1)
            if i - 1 >= 0 and (i - 1, j) not in visited and grid[i-1][j] == "1":
                visited.add((i - 1, j))
                backtracking(i - 1, j)
            if j - 1 >= 0 and (i, j -1) not in visited and grid[i][j-1] == "1":
                visited.add((i, j - 1))
                backtracking(i, j-1)
        count = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1" and (i, j) not in visited:
                    visited.add((i, j))
                    backtracking(i, j)
                    count += 1
        return count