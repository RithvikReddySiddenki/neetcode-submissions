class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        h = {}
        for task in tasks:
            if task not in h:
                h[task] = 1
            else:
                h[task] += 1
        heap = []
        for element in h:
            heap.append([-h[element], element])
        heapq.heapify(heap)
        elements_waiting = deque()
        count = 0
        while len(heap) > 0 or len(elements_waiting) > 0:
            count += 1
            if not heap and elements_waiting:
                count = elements_waiting[0][0]
            if len(elements_waiting) > 0 and elements_waiting[0][0] == count: 
                element = elements_waiting.popleft()
                heapq.heappush(heap, element[1])
            if len(heap) > 0:
                e = heapq.heappop(heap)
                e[0] += 1
                if e[0] != 0:
                    elements_waiting.append([count + n + 1, e])
        return count
            
        