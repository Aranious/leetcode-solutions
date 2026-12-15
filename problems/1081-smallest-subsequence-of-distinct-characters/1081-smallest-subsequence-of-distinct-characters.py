class Solution:
    def smallestSubsequence(self, s: str) -> str:
        last = {c: i for i, c in enumerate(s)}   # last occurrence of each char
        stack = []
        seen = set()

        for i, c in enumerate(s):
            if c in seen:
                continue                          # already placed

            while stack and stack[-1] > c and last[stack[-1]] > i:
                seen.remove(stack.pop())          # safe to remove; it appears later

            stack.append(c)
            seen.add(c)

        return "".join(stack)