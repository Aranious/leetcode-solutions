class Solution:
    def minimumPairRemoval(self, nums: list[int]) -> int:
        ops = 0
        while len(nums) > 1:
            # already non-decreasing? done
            if all(nums[i] <= nums[i + 1] for i in range(len(nums) - 1)):
                return ops

            # leftmost adjacent pair with minimum sum
            best_i = 0
            best_sum = nums[0] + nums[1]
            for i in range(1, len(nums) - 1):
                s = nums[i] + nums[i + 1]
                if s < best_sum:          # strict `<` keeps the LEFTMOST on ties
                    best_sum = s
                    best_i = i

            # replace the pair with their sum
            nums[best_i:best_i + 2] = [best_sum]
            ops += 1

        return ops