class Solution:
    def getSum(self, a: int, b: int) -> int:
        #optimal solution using the function call
        mask=0xffffffff #all the bit of 1's as f
        result=0
        carry=0
        max_int=0x7fffffff
        
        def solve(a,b):
            if b==0:
                return a if a<=max_int else ~(a ^ mask)

            else:
                return solve ((a^b)&mask ,((a&b)<<1)&mask)

        return solve(a,b)

