
class Solution:
    def calPoints(self, operations: List[str]) -> int:
        #optimal solution
        stack=[]
        for nums in operations:
            if nums=="C":
                stack.pop()
            elif nums=="+":
                stack.append(stack[-1]+stack[-2])
            elif nums=="D":
                stack.append(stack[-1]*2)
            else:
                stack.append(int(nums))
        return sum(stack)

        