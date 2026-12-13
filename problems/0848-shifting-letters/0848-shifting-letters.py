class Solution:
    def shiftingLetters(self, s: str, shifts: list[int]) -> str:
        def shift(char, k):
            return chr((ord(char) - ord('a') + k) % 26 + ord('a'))

        parts = []
        total = 0
        for char, k in zip(reversed(s), reversed(shifts)):
            total = (total + k) % 26          # suffix sum so far
            parts.append(shift(char, total))

        return "".join(reversed(parts))