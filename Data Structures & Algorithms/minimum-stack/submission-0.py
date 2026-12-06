class MinStack:

    def __init__(self):
        self.stack = []
        self.prefix = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        self.prefix.append(min(self.prefix[-1], val) if self.prefix else val)
        return None

    def pop(self) -> None:
        self.stack.pop()
        self.prefix.pop()
        
        return None

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.prefix[-1]