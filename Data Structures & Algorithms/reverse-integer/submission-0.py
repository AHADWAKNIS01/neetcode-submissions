class Solution:
    def reverse(self, x: int) -> int:
        #brute force approach using fomrula[::-1]
        # limit=2**31-1 if x>0 else limit=2**-31
        limit = "2147483647" if x >= 0 else "2147483648"
        
        digit=str(x).lstrip("-")[::-1] #remove the negative sign

        if len(limit)<len(digit):
            return 0

        if len(limit)==len(digit)  and  digit>limit:
            return 0

        if x<0:
            return int("-" + digit)
        
        return int(digit)
        

        