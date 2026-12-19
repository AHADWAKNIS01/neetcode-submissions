class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []

        char_map = {
        "2": "abc",
        "3": "def",
        "4": "ghi",
        "5": "jkl",
        "6": "mno",
        "7": "pqrs",
        "8": "tuv",
        "9": "wxyz"
        }

        
        result=[]
        def solver(index,subset):
            if index==len(digits):
                result.append(subset)
                return

            val=digits[index]


            for num in char_map[val]:
                solver(index+1,subset+num)

        solver(0,"")
        return result
