class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:

        board = ["." * n for _ in range(n)]
        result = []

        left_row = [0] * n
        upper_daigonal = [0] * (2 * n - 1)
        lower_daigonal = [0] * (2 * n - 1)

        def solver(board, col, upper_daigonal, lower_daigonal):
            if col == n:
                result.append(board[:])
                return

            for row in range(n):
                if (left_row[row] == 0 and
                    upper_daigonal[row + col] == 0 and
                    lower_daigonal[n - 1 + row - col] == 0):

                    board[row] = board[row][:col] + "Q" + board[row][col + 1:]

                    left_row[row] = 1
                    upper_daigonal[row + col] = 1
                    lower_daigonal[n - 1 + row - col] = 1

                    solver(board, col + 1, upper_daigonal, lower_daigonal)

                    board[row] = board[row][:col] + "." + board[row][col + 1:]

                    left_row[row] = 0
                    upper_daigonal[row + col] = 0
                    lower_daigonal[n - 1 + row - col] = 0

        solver(board, 0, upper_daigonal, lower_daigonal)

        return result