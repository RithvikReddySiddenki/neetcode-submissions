class MinStack:

    def __init__(self):
        self.sk = []
        self.minsk = []
    def push(self, val: int) -> None:
        self.sk.append(val)
        if len(self.minsk) == 0:
            self.minsk.append(val)
        else:
            self.minsk.append(min(self.minsk[-1], val))
    def pop(self) -> None:
        self.sk.pop()
        self.minsk.pop()
    def top(self) -> int:
        return self.sk[-1]

    def getMin(self) -> int:
        return self.minsk[-1]
        
