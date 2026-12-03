class TimeMap:

    def __init__(self):
        # "key" = [(timestamp, val)]
        self.m = {}
    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.m:
            self.m[key].append((timestamp, value))
        else:
            self.m[key] = [(timestamp, value)]
    def get(self, key: str, timestamp: int) -> str:
        if key not in self.m:
            return ""

        left = 0
        right = len(self.m[key]) - 1
        best = -1
        while left <= right:
            mid = (left + right) // 2
            if self.m[key][mid][0] <= timestamp:
                best = mid
                left = mid + 1
            else:
                right = mid - 1
        if best == -1:
            return ""
        return self.m[key][best][1]
            
        
        
