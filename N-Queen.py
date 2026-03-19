def safe(grid, i, j):
    # Check column
    for a in range(i):
        if grid[a][j] == 'Q':
            return False

    # Check upper-left diagonal
    x, y = i, j
    while x >= 0 and y >= 0:
        if grid[x][y] == 'Q':
            return False
        x -= 1
        y -= 1

    # Check upper-right diagonal
    x, y = i, j
    while x >= 0 and y < len(grid[0]):
        if grid[x][y] == 'Q':
            return False
        x -= 1
        y += 1   # <-- fixed here

    return True


def addSol(grid, ans):
    temp = []
    for i in grid:
        tempRow = []
        for j in i:
            tempRow.append(j)
        temp.append(tempRow)   # <-- fixed indentation
    ans.append(temp)


def solve(grid, ans, currRow):
    if currRow == len(grid):
        addSol(grid, ans)
        return

    for i in range(len(grid[0])):
        if safe(grid, currRow, i):
            grid[currRow][i] = 'Q'
            solve(grid, ans, currRow + 1)
            grid[currRow][i] = '.'

    return


def solution(n):
    grid = [['.' for _ in range(n)] for _ in range(n)]
    ans = []
    solve(grid, ans, 0)
    return ans


# Example run
for sol in solution(4):
    for row in sol:
        print(" ".join(row))
    print()