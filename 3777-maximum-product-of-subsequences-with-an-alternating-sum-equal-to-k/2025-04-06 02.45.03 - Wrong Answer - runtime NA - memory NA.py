class Solution(object):
    def maxProduct(self, nums, k, limit):
        from functools import lru_cache

        res = [-1]  # Use list to store result by reference

        @lru_cache(None)
        def dfs(i, curr_sum, is_even, prod):
            if prod > limit:
                return
            if i == len(nums):
                if curr_sum == k and prod > 0:
                    res[0] = max(res[0], prod)
                return
            # Skip nums[i]
            dfs(i + 1, curr_sum, is_even, prod)

            # Include nums[i]
            val = nums[i]
            new_sum = curr_sum + val if is_even else curr_sum - val
            new_prod = prod * val if prod else val  # Handle first multiplication
            dfs(i + 1, new_sum, not is_even, new_prod)

        dfs(0, 0, True, 0)
        return res[0]
