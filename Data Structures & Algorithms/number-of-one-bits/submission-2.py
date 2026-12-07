class Solution:
    def hammingWeight(self, n: int) -> int:
        #optimal approach:using formula n&(n-1) this basically remove the last set bit 
        count=0
        while n>0:
            n=n&(n-1)
            count+=1

        return count


