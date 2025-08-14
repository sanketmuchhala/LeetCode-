from functools import lru_cache

class Solution:
    def maxProduct(self, nums, k, limit):
class Solution:
    def minimumPairRemoval(self, nums):
        nums = list(nums)  # Ensure it's a mutable list
        operations = 0

        while not self.is_non_decreasing(nums):
            min_sum = float('inf')
            index = -1
            # Find the adjacent pair with the minimum sum
            for i in range(len(nums) - 1):
                pair_sum = nums[i] + nums[i + 1]
                if pair_sum < min_sum:
                    min_sum = pair_sum
                    index = i
            # Merge the pair
            merged = nums[index] + nums[index + 1]
            nums[index] = merged
            nums.pop(index + 1)
            operations += 1

        return operations

    def is_non_decreasing(self, arr):
        return all(arr[i] >= arr[i - 1] for i in range(1, len(arr)))
