class Solution:
    def isValid(self, s: str) -> bool:
        # "([]{}())"
        stack = []
        for i in range(len(s)):
            if s[i] == '(' or s[i] == '[' or s[i] == '{':
                stack.append(s[i])
            else:
                if len(stack) != 0:
                    last = stack.pop()
                else:
                    last = ''
                if s[i] == ')' and last != '(':
                    return False
                if s[i] == ']' and last != '[':
                    return False
                if s[i] == '}' and last != '{':
                    return False
        if len(stack) != 0:
            return False
        return True