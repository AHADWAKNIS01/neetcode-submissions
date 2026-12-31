class MyQueue:

    def __init__(self):
        self.stack=[]
        self.stack1=[]
        

    def push(self, x: int) -> None:
        while self.stack:
            self.stack1.append(self.stack.pop())
        self.stack.append(x)
        while self.stack1:
            self.stack.append(self.stack1.pop())
        
        

    def pop(self) -> int:
        if not self.stack:
            return -1
        else:
            return self.stack.pop()
        

    def peek(self) -> int:
        if not self.stack:
            return -1
        else:
            return self.stack[-1]
        

    def empty(self) -> bool:
        if not self.stack:
            return True
        return False
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()