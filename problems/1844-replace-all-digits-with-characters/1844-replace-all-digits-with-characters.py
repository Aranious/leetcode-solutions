class Solution:
    def replaceDigits(self, s: str) -> str:
        n = len(s)
        def shift(char, idx):
            return chr(ord(char) + int(idx))  

        parts = []
        for i in range(n):
            if i % 2 != 0:
                parts.append(shift(s[i-1], int(s[i])))
            else:
                parts.append(s[i])

        return "".join(parts)