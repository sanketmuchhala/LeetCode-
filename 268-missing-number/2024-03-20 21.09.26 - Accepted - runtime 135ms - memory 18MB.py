class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        nums.sort()

        if nums[-1] != len(nums): return len(nums)
        if nums[0] != 0: return 0

        for i in range (1,len(nums)):
            tmp = nums[i-1] + 1
            print(tmp)
            if nums[i] != tmp:
                return tmp