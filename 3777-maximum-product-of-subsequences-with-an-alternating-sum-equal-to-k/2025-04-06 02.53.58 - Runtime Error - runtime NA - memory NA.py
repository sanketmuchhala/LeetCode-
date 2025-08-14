from functools import lru_cache
from collections import defaultdict

class Solution:
    def maxProduct(nums, k, limit):
        dp = defaultdict(int)
        for num in nums:
            new_dp = defaultdict(int)
            for (current_sum, current_parity) in list(dp.keys()):
                current_product = dp[(current_sum, current_parity)]
    
                # Option 1: skip the current num
                if new_dp[(current_sum, current_parity)] < current_product:
                    new_dp[(current_sum, current_parity)] = current_product
    
                # Option 2: include the current num
                contribution = num if current_parity == 0 else -num
                new_sum = current_sum + contribution
                new_parity = 1 - current_parity
                new_product = current_product * num
    
                if new_product > limit:
                    continue
    
                if new_dp[(new_sum, new_parity)] < new_product:
                    new_dp[(new_sum, new_parity)] = new_product
    
            # Handle the case where current num is the first element in the subsequence
            new_sum_first = num
            new_parity_first = 1
            new_product_first = num
            if new_product_first <= limit:
                if new_dp[(new_sum_first, new_parity_first)] < new_product_first:
                    new_dp[(new_sum_first, new_parity_first)] = new_product_first
    
            # Update dp to new_dp
            dp = new_dp
    
        max_prod = -1
        for (s, p) in dp:
            if s == k:
                if dp[(s, p)] <= limit and dp[(s, p)] > max_prod:
                    max_prod = dp[(s, p)]
        
        return max_prod if max_prod != -1 else -1
