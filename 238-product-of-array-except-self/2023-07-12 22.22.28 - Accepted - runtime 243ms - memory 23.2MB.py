class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod = 1
        zero_count = nums.count(0)  # Count the number of zeros in the array

        if zero_count > 1:
            # If there are more than one zero, all elements in the resulting array will be zero
            nums = [0] * len(nums)

        else:
            for i in nums:
                if i == 0:
                    # If the current element is zero, skip the multiplication and assign zero directly
                    continue
                prod *= i
            
            for i in range(len(nums)):
                
                if zero_count == 1:
                    # If there is exactly one zero, the result will be zero except for the zero element
                    nums[i] = 0 if nums[i] != 0 else prod
                else:
                    # Divide by the current element if it's not zero, otherwise assign zero
                    nums[i] = prod // nums[i] if nums[i] != 0 else 0
            
        return nums
