class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        #optimal approch:first find the mid in linear array then find mid as per 2d array using the formula 
        n=len(matrix)
        m=len(matrix[0])

        left=0
        right=n*m-1

        while left<=right:
            mid=(left+right)//2
        #actual mid row column find using formula:
            row=mid//m
            column=mid%m

            if matrix[row][column]==target:
                return True
            elif matrix[row][column]<target:
                left=mid+1
            else:
                right=mid-1

        return False


        