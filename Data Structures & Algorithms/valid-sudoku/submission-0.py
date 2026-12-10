class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
    
        #brute force approah first check row wise and then check columen wise and then check 3X3 box 
        #checking row wise
        for r in range(9):
            seen=set()
            for c in range(9):
                value=board[r][c]

                if value==".":
                     continue

                if value in seen:
                    return False

                seen.add(value)
        
        #checking column wise
        for c in range(9):
            seen=set()
            for r in range(9):

                value=board[r][c]
                if value==".":
                     continue

                if value in seen:
                    return False

                seen.add(value)

        for row in range(0,9,3):
            for column in range(0,9,3):
                seen=set()

                for r in range(row,row+3):
                    for c in range(column,column+3):
                        value=board[r][c]

                        if value==".":
                            continue
                        if value in seen:
                            return False
                        
                        seen.add(value)

        return True



        