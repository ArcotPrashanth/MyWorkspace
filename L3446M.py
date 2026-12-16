# Sort Matrix by Diagonals
class Solution:
    def sortMatrix(self, grid: List[List[int]]) -> List[List[int]]:
        n = len(grid)

        # non-increasing order
        for start_row in range(n):
            diagonal = []
            row = start_row
            col = 0

            while row < n and col < n:
                diagonal.append(grid[row][col])
                row += 1
                col += 1

            diagonal.sort(reverse=True)
            print(diagonal)
            row = start_row
            col = 0
            for value in diagonal:
                grid[row][col] = value
                row += 1
                col += 1
                
        # non-decreasing order
        for start_col in range(1, n):
            diagonal = []
            row = 0
            col = start_col

            while row < n and col < n:
                diagonal.append(grid[row][col])
                row += 1
                col += 1

            diagonal.sort()
            print(diagonal)
            row = 0
            col = start_col
            for value in diagonal:
                grid[row][col] = value
                row += 1
                col += 1
        print(grid)
        return grid
