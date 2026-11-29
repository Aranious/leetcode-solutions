class Solution:
    def findShortestSubArray(self, nums: list[int]) -> int:
        freq = Counter(nums)
        first = {}
        last = {}
        degree = max(freq.values())
        
        for i, x in enumerate(nums):
            if x not in first:
                first[x] = i
            last[x] = i

        
        best = len(nums)

        for x in freq:
            if freq[x] == degree:
                length = last[x] - first[x] + 1
                best = min(best, length)

        return best