class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        

        pos = {value: i for i, value in enumerate(nums)}   # value -> index

        for old, new in operations:
            idx = pos[old]
            nums[idx] = new
            pos[new] = idx
            del pos[old]
        return nums