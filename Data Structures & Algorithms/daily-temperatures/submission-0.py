class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        ans = [0] * len(temperatures)
        sk = []
        for i in range(len(temperatures)):
            while len(sk) > 0 and temperatures[i] > sk[-1][1]:
                ans[sk[-1][0]] = i - sk[-1][0]
                sk.pop()
            sk.append((i, temperatures[i]))
        return ans
            
                
        