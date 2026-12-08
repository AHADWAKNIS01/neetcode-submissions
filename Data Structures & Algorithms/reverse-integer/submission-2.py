class Solution:
    def reverse(self, x: int) -> int:
        #optimal approach
        positive = x > 0

        if x > 0:
            x = -x

        result = 0
        limit = -7 if positive else -8

        while x != 0:
            digit = x % 10

            if digit != 0:
                digit -= 10

            x = (x - digit) // 10

            if result < -214748364 or (result == -214748364 and digit < limit):
                return 0

            result=result*10+digit

        return -result if positive else result




        