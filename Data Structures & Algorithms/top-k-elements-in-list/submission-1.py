class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        m = {}
        for num in nums:
            if num not in m:
                m[num] = 1
            else:
                m[num] += 1
        ans = []
        for i in range(k):
            ma = max(m, key=m.get)
            ans.append(ma)
            m[ma] = 0
        return ans
            