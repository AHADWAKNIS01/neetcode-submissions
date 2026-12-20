class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        #brute force approach
        
        board=["." * n for _ in range(n)]
        result=[]

        

        def issafe(row,col):
            duprow=row
            dupcol=col

             # Upper-left diagonal
            while row >= 0 and col >= 0:
                if board[row][col] == "Q":
                    return False
                row -= 1
                col -= 1

            row = duprow
            col = dupcol

            # Same column
            while row >= 0:
                if board[row][col] == "Q":
                    return False
                row -= 1

            row = duprow
            col = dupcol

            # Upper-right diagonal
            while row >= 0 and col < n:
                if board[row][col] == "Q":
                    return False
                row -= 1
                col += 1

            return True

        def solver(row):

            if row == n:
                result.append(board[:])
                return

            for col in range(n):

                if issafe(row, col):

                    board[row] = board[row][:col] + "Q" + board[row][col+1:]

                    solver(row + 1)

                    board[row] = board[row][:col] + "." + board[row][col+1:]

        solver(0)
        return result



        