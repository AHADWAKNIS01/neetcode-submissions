class Solution:
    def hammingWeight(self, n: int) -> int:
        #bruteforce:using division and remainder method
        count=0
        while n>0:
            if n%2==1:
                count+=1
            
            n=n//2

        return count