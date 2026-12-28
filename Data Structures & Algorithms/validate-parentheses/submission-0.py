class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        for num in s:
            if num=="(" or num=="[" or num=="{":
                stack.append(num)
            elif num==")" or num=="]" or num=="}":
                if not stack:
                    return False
                top=stack.pop()
                
            
                if (num==")" and top!="(") or \
                (num=="]" and top!="[") or \
                (num=="}" and top!="{"):
                    return False

        return len(stack)==0


                
        