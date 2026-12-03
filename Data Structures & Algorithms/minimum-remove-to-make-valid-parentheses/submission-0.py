class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        stack = []
        count = 0;
        for i in range(len(s)):
            if s[i] == '(':
                stack.append('(')
                count += 1
            elif s[i] == ')':
                if count > 0:
                    stack.append(')')
                    count -= 1
            else:
                stack.append(s[i])
        newstring = []
        for c in reversed(stack):
            if c == '(' and count > 0:
                count -= 1;
            else:
                newstring.append(c)
        return "".join(reversed(newstring))
                    

                
            

