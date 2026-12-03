class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        sk = []
        ans = 0
        for i in range(len(position)):
            sk.append((position[i], speed[i]))
        sk = sorted(sk, key=lambda x: x[0], reverse=True)
        i = 0
        maxTime = 0
        while i < len(position):
            cur = ((target - sk[i][0]) / (sk[i][1]))
            if cur > maxTime:
                ans += 1
                maxTime = cur
            i += 1
        return ans


            
        

        