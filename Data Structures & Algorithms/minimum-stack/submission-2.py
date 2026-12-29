class MinStack:
#optimal solution make the two list for  contain all element and one contain only top of element
    def __init__(self):
        self.stack=[]
        self.minStack=[]
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.minStack or val<=self.minStack[-1]:
            self.minStack.append(val)
        

    def pop(self) -> None:
        if self.stack[-1]==self.minStack[-1]:
            self.minStack.pop()
        self.stack.pop()
        

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return self.minStack[-1]
        
