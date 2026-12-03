class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # check rows
        for i in range(len(board)):
            m = {}
            for j in range(len(board[0])):
                if board[i][j] != '.' and board[i][j] not in m:
                    m[board[i][j]] = 1
                elif board[i][j] != '.':
                    return False
        # check columns
        for i in range(len(board[0])):
            m = {}
            for j in range(len(board)):
                if board[j][i] != '.' and board[j][i] not in m:
                    m[board[j][i]] = 1
                elif board[j][i] != '.':
                    return False
        # check nine 3 x 3 sub-boxes
        for i in range (0, 9, 3):
            for j in range(0, 9, 3):
                m = {}
                for k in range(i, i + 3):
                    for l in range(j, j + 3):
                        if board[k][l] != '.' and board[k][l] not in m:
                            m[board[k][l]] = 1
                        elif board[k][l] != '.':
                            return False
        return True
        
                
