import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.heap = []
        for i in range(len(nums)):
            self.heap.append(-nums[i])
        heapq.heapify(self.heap)
        self.k = k
    def add(self, val: int) -> int:
        heapq.heappush(self.heap, -val)
        a = 0
        removed = []
        for i in range(self.k):
            a = heapq.heappop(self.heap)
            removed.append(a)
        for i in range(len(removed)):
            heapq.heappush(self.heap, removed[i])
        return -a
