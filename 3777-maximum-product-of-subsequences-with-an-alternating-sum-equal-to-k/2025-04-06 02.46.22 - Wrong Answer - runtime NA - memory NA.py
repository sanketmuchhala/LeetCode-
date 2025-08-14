from functools import lru_cache

class Solution:
    def maxProduct(self, nums, k, limit):
        n = len(nums)
        res = -1

        @lru_cache(None)
        def dfs(i, curr_sum, is_even, prod, picked):
            nonlocal res
            if prod > limit:
                return
            if i == n:
                if picked and curr_sum == k and prod <= limit:
                    # Reject product = 0 unless no other way
                    if prod > 0:
                        res = max(res, prod)
                    elif res == -1:
                        res = max(res, prod)  # update to 0 if it's the only valid one
                return

            # Skip current number
            dfs(i + 1, curr_sum, is_even, prod, picked)

            # Include current number
            val = nums[i]
            new_sum = curr_sum + val if is_even else curr_sum - val
            new_prod = prod * val if picked else val
            dfs(i + 1, new_sum, not is_even, new_prod, True)

        dfs(0, 0, True, 1, False)
        return res
