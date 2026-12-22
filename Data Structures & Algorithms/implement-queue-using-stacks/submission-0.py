class MyQueue:

    def __init__(self):
        self.stack = []
        self.stack2 = [] 

    def push(self, x: int) -> None:
        self.stack.append(x)

    def pop(self) -> int:
        while len(self.stack)>1: 
            self.stack2.append(self.stack.pop())
        ret = self.stack.pop()
        while self.stack2: 
            self.stack.append(self.stack2.pop())
        return ret
    def peek(self) -> int:
        while len(self.stack)>1: 
            self.stack2.append(self.stack.pop())
        ret = self.stack[-1]
        while self.stack2: 
            self.stack.append(self.stack2.pop())
        return ret

    def empty(self) -> bool:
        if self.stack: 
            return False
        return True


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()