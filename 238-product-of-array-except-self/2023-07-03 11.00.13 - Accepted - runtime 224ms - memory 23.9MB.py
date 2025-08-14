class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        result = [1] * n
        prod = 1

        # Calculate product of all elements to the left of each index
        for i in range(n):
            result[i] *= prod
            prod *= nums[i]

        prod = 1

        # Calculate product of all elements to the right of each index
        for i in range(n-1, -1, -1):
            result[i] *= prod
            prod *= nums[i]

        return result
