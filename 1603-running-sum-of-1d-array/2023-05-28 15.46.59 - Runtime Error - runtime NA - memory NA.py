class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:
        runnningSum = []
        tmp = 0
        for num in nums:
            tmp += num
            runningSum.append(tmp)
        
        return runningSum