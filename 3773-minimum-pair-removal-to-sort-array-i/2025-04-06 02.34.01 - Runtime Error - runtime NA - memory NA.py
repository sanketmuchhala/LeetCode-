class Solution:
    def minOperations(self, nums:
        def is_non_decreasing(arr):
            for i in range(1, len(arr)):
                if arr[i] < arr[i-1]:
                    return False
            return True
        
        count = 0
        current = nums.copy()
        while not is_non_decreasing(current):
            if len(current) <= 1:
                break
            min_sum = float('inf')
            min_index = -1
            for i in range(len(current) - 1):
                s = current[i] + current[i+1]
                if s < min_sum:
                    min_sum = s
                    min_index = i
            # Merge the pair at min_index
            current = current[:min_index] + [min_sum] + current[min_index+2:]
            count += 1
        return count
