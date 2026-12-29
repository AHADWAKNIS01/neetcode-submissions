class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        self.stack=[]
        #optimal solution and use the less token 
        

        for num in tokens:
            
            if num == "+":
                b = self.stack.pop()
                a = self.stack.pop()
                self.stack.append(a + b)
            
            elif num == "-":
                b = self.stack.pop()
                a = self.stack.pop()
                self.stack.append(a - b)

            elif num == "*":
                b = self.stack.pop()
                a = self.stack.pop()
                self.stack.append(a * b)
            elif num == "/":
                b = self.stack.pop()
                a = self.stack.pop()
                self.stack.append(int(a / b))
            else:
                self.stack.append(int(num))
        return self.stack[-1]
                
        