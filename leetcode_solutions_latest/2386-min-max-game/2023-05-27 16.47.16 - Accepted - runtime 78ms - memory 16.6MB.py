class Solution:
    def minMaxGame(self, nums: List[int]) -> int:
        newNums = []
        isMax = False
        while len(nums) != 1:
            for i in range(0, len(nums) - 1, 2):
                if not isMax:
                    newNums.append(min(nums[i], nums[i + 1]))
                    isMax = True
                else:
                    newNums.append(max(nums[i], nums[i + 1]))
                    isMax = False
            nums = newNums
            newNums = []
        return nums[0]