class Solution:
    def isPalindrome(self, s: str) -> bool:
        #brute force approcah
        result=""
        #loop with string
        for chars in s:
            
            if chars.isalnum():
                result+=chars.lower()

        if result==result[::-1]:
            return True

        return False

        