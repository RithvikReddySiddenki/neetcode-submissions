class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for s in strs:
            encoded_string = encoded_string + s + "divider"
        return encoded_string
    def decode(self, s: str) -> List[str]:
        decoded_strs = s.split("divider")
        decoded_strs.pop()
        return decoded_strs