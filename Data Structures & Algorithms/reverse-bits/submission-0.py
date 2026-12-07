class Solution:
    def reverseBits(self, n: int) -> int:
        #brute force approach:first convert to binary then fill 32 bit with zero and then reverse using[::-1] then convert to integer
        binary=bin(n)[2:]
        binary=binary.zfill(32)
        reverse=binary[::-1]
        
        return int(reverse,2)