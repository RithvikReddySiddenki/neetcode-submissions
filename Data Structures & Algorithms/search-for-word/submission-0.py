class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        if len(word) > len(board) * len(board[0]):
            return False
        visited = set()
        count = 0
        def backtracking(i, j, count):
            if count == len(word):
                return True
            if i + 1 < len(board) and board[i + 1][j] == word[count] and (i + 1, j) not in visited:
                visited.add((i + 1, j))
                if backtracking(i + 1, j, count + 1):
                    return True
                visited.remove((i + 1, j))
            if j + 1 < len(board[0]) and board[i][j + 1] == word[count] and (i, j+ 1) not in visited:
                visited.add((i, j + 1))
                if backtracking(i, j + 1, count + 1):
                    return True
                visited.remove((i, j + 1))
            if i - 1 >= 0 and board[i - 1][j] == word[count] and (i - 1, j) not in visited:
                visited.add((i - 1, j))
                if backtracking(i - 1, j, count + 1):
                    return True
                visited.remove((i - 1, j))
            if j - 1 >= 0 and board[i][j - 1] == word[count] and (i, j - 1)  not in visited:
                visited.add((i, j - 1))
                if backtracking(i , j - 1, count + 1):
                    return True
                visited.remove((i, j - 1))
            return False
        for i in range (len(board)):
            for j in range (len(board[0])):
                if board[i][j] == word[0]:
                    visited.add((i, j))
                    if backtracking(i, j, 1):
                        return True
                    visited.remove((i, j))
        return False