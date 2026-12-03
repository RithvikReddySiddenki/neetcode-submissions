class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        sk = []
        for token in tokens:
            if token not in ["+", "-", "*", "/"]:
                sk.append(int(token))
            else:
                first = sk.pop()
                second = sk.pop()
                if token == "+":
                    sk.append(second + first)
                elif token == "-":
                    sk.append(second - first)
                elif token == "*":
                    sk.append(second * first)
                elif token == "/":
                    sk.append(int(second / first))
        ans = sk.pop()
        return ans