class MyQueue:

    def __init__(self):
        
        self.stack1 = []
        self.stack2 = []

    def push(self, x: int) -> None:
        
        self.stack2.append(x)

    def pop(self) -> int:
        
        if self.stack2 and not self.stack1:

            self.move_elements()
        
        return self.stack1.pop()

    def peek(self) -> int:
        if self.stack2 and not self.stack1:

            self.move_elements()

        return self.stack1[-1]

    def empty(self) -> bool:
        return ( not self.stack1 and not self.stack2)


    def move_elements(self):

        while self.stack2:

            self.stack1.append(self.stack2.pop()) 
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()