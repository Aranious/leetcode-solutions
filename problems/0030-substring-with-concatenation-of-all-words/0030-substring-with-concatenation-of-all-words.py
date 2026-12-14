from collections import Counter
class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:
        if not words:
            return []
        w = len(words[0])
        total = w * len(words)
        target = Counter(words)
        ans = []
        for left in range(len(s) - total + 1):
            window = [s[i:i+w] for i in range(left, left+total, w)]
            if Counter(window) == target:
                ans.append(left)
        return ans