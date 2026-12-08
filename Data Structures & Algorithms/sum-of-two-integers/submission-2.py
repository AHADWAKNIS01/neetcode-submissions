class Solution:
    def getSum(self, a: int, b: int) -> int:
        #better approach 
        mask=0xffffffff #all the bit of 1's as f
        result=0
        carry=0
        max_int=0x7fffffff

        while b:
            carry=(a&b)<<1 #calculate teh carry then left shift it 
            a=(a^b) & mask #calcuate the sum then mask with it 
            b=carry&mask #nwo mask the carry
            #mask is done to stop bit at 32 bit

        return a if a<=max_int else ~(a ^ mask)

