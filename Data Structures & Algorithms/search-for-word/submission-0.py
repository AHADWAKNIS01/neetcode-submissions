class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        n=len(board)
        m=len(board[0])
        def solver(r,c,index,visited):
            #optimal solution

            if index==len(word):
                return True

            if r<0 or c<0 or r>=n or c>=m :
                return False

            if (r,c) in visited or  board[r][c]!=word[index]:
                return False
            visited.add((r,c))

            found=(
                solver(r+1,c,index+1,visited) or 
                solver(r-1,c,index+1,visited) or 
                solver(r,c-1,index+1,visited) or 
                solver(r,c+1,index+1,visited)
            )
            visited.remove((r,c))
            return found

        for r in range(n):
            for c in range(m):
                if solver(r, c, 0, set()):

                    return True
        return False


        