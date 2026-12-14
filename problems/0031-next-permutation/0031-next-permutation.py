class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        n = len(nums)

        # 1. find pivot: rightmost i with nums[i] < nums[i+1]
        i = n - 2
        while i >= 0 and nums[i] >= nums[i + 1]:
            i -= 1

        if i >= 0:
            # 2. find rightmost j > i with nums[j] > nums[i]
            j = n - 1
            while nums[j] <= nums[i]:
                j -= 1
            # 3. swap
            nums[i], nums[j] = nums[j], nums[i]

        # 4. reverse suffix (works for both cases: pivot found or not)
        nums[i + 1:] = reversed(nums[i + 1:])