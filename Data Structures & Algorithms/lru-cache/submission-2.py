class LRUCache:

    def __init__(self, capacity: int):
        self.h = OrderedDict()
        self.capacity = capacity
        self.size = 0
    def get(self, key: int) -> int:
        if self.h.get(key) == None:
            return -1
        else:
            v = self.h[key]
            del self.h[key]
            self.size -= 1
            self.put(key, v)
            return v
    def put(self, key: int, value: int) -> None:
        if self.h.get(key) != None:
            del self.h[key]
            self.h[key] = value
            return
        if self.size == self.capacity:
            self.h.popitem(last=False)
            self.h[key] = value
        else:
            self.h[key] = value
            self.size += 1
