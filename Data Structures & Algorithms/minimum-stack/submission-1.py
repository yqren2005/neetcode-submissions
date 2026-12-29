class MinStack:

    def __init__(self):
        # use only 1 stack, track diff
        self.stack = []
        self.min_val = 0
        

    def push(self, val: int) -> None:
        if not self.stack:
            self.stack.append(0)
            self.min_val = val
        else:
            diff = val - self.min_val
            self.stack.append(diff)
            if diff < 0:
                self.min_val = val
        

    def pop(self) -> None:
        diff = self.stack.pop()
        if diff < 0:
            self.min_val -= diff
        

    def top(self) -> int:
        if self.stack[-1] < 0:
            return self.min_val
        return self.stack[-1] + self.min_val


    def getMin(self) -> int:
        return self.min_val
    
        
