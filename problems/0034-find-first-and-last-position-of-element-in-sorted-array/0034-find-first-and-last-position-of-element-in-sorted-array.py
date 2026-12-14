class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def lower_bound(nums, target):
            left, right = 0, len(nums)          # right exclusive
            while left < right:
                mid = (left + right) // 2
                if nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid
            return left                          # first i with nums[i] >= target

        first = lower_bound(nums, target)
        if first == len(nums) or nums[first] != target:
            return [-1, -1]
        return [first, lower_bound(nums, target + 1) - 1]