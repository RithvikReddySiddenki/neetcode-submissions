class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        q = deque()
        fresh = 0
        minutes = 0

        rows = len(grid)
        cols = len(grid[0])

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 2:
                    q.append((i, j))
                elif grid[i][j] == 1:
                    fresh += 1

        while len(q) != 0 and fresh > 0:
            for _ in range(len(q)):
                i, j = q.popleft()

                if i + 1 < rows and grid[i + 1][j] == 1:
                    grid[i + 1][j] = 2
                    q.append((i + 1, j))
                    fresh -= 1

                if i - 1 >= 0 and grid[i - 1][j] == 1:
                    grid[i - 1][j] = 2
                    q.append((i - 1, j))
                    fresh -= 1

                if j + 1 < cols and grid[i][j + 1] == 1:
                    grid[i][j + 1] = 2
                    q.append((i, j + 1))
                    fresh -= 1

                if j - 1 >= 0 and grid[i][j - 1] == 1:
                    grid[i][j - 1] = 2
                    q.append((i, j - 1))
                    fresh -= 1

            minutes += 1

        if fresh == 0:
            return minutes

        return -1