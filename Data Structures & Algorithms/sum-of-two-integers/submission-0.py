class Solution:
    def getSum(self, a: int, b: int) -> int:
        #brute force approach
        mask=0xffffffff #all the bit of 1's as f
        result=0
        carry=0
        max_int=0x7fffffff

        for i in range(32):
            bit_a=(a>>i)&1#remove last bit by right shift
            bit_b=(b>>i)&1

            sum=bit_a ^ bit_b ^ carry #actual sum
            carry=(bit_a & bit_b)|(bit_a&carry)|(bit_b&carry)
            result |=sum<<i #preserve the old as this it means |

        return result if result <=max_int else ~(result^mask)