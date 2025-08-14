class Solution:
    def arraySign(self, nums: List[int]) -> int:
        sign = 1
        for num in nums:
            if num == 0:
                return 0  # If any number is zero, the product is zero
            elif num < 0:
                sign *= -1  # Flip the sign for each negative number
        return sign