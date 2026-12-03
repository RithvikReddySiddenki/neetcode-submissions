class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        h = {}
        ans = []
        for word in strs:
            sorted_word = ''.join(sorted(word))
            if sorted_word not in h:
                h[sorted_word] = []
                h[sorted_word].append(word)
            else:
                h[sorted_word].append(word)
        for element in h:
            ans.append(h[element])
        return ans
