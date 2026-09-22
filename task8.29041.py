def isSafe(board, row, col, n):
    i = row - 1
    j = col - 1
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1
    i = row - 1
    j = col + 1
    while i >= 0 and j < n:
        if board[i][j] == 1:
            return False
        i -= 1
        j += 1
    i = row - 1
    while i >= 0:
        if board[i][col] == 1:
            return False
        i -= 1
    return True
n = 4
board = [[0 for _ in range(n)] for _ in range(n)]
board[0][1] = 1
result = isSafe(board, 1, 2, n)
print("Existing queen: Row 1, Column 2")
print("New queen: Row 2, Column 3")
if result:
    print("Queen can be placed safely")
else:
    print("Queen cannot be placed safely")
