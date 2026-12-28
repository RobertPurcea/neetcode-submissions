class MinStack:
    def __init__(self):
        self.stack = []
        self.mins = []

    def push(self, val: int) -> None:
        prev_min = self.mins[-1] if self.mins else float('inf')
        new_min = min(prev_min, val)
        self.mins.append(new_min)

        self.stack.append(val)

    def pop(self) -> None:
        self.stack.pop()
        self.mins.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.mins[-1]
