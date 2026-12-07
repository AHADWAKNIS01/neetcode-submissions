class Solution:
    def hammingWeight(self, n: int) -> int:
        #better approach:using bit wise operate first check the remainder using and operator then  divide using the shif operator
        count=0
        while n>0:
            if n & 1==1:
                count+=1
            
            n=n>>1

        return count

