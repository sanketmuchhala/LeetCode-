class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod, arr = 1, []

        for i in nums:
            prod *= i

        for i in range(len(nums)):
            if nums[i] != 0:
                nums[i] = int(prod / nums[i])
            else:
                nums[i] = 0  # or handle the zero division case in a way that suits your problem

        return nums
