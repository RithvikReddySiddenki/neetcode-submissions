class Solution:
    def isPalindrome(self, s: str) -> bool:
        new_s = ""
        for char in s:
            if char.isalnum():
                new_s += char.lower()
        start = 0
        end = len(new_s) - 1

        while start < end:
            if new_s[start] != new_s[end]:
                return False
            else:
                start += 1
                end -= 1
        return True

        