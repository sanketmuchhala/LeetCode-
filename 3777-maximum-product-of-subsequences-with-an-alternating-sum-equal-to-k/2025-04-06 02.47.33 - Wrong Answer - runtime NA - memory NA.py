from functools import lru_cache

class Solution:
    def maxProduct(self, nums, k, limit):
        n = len(nums)
        best = [-1]  # Use list to mutate inside dfs

        @lru_cache(None)
        def dfs(i, alt_sum, is_even, prod, picked):
            if prod > limit:
                return
            if i == n:
                if picked and alt_sum == k:
                    if prod > 0:
                        best[0] = max(best[0], prod)
                    elif best[0] == -1:
                        best[0] = 0
                return

            # Skip nums[i]
            dfs(i + 1, alt_sum, is_even, prod, picked)

            # Include nums[i]
            val = nums[i]
            new_alt_sum = alt_sum + val if is_even else alt_sum - val
            new_prod = prod * val if picked else val
            dfs(i + 1, new_alt_sum, not is_even, new_prod, True)

        dfs(0, 0, True, 1, False)
        return best[0]
