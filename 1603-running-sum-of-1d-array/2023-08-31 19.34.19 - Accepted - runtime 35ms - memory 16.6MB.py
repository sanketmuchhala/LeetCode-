# class Solution:
#     def runningSum(self, nums: List[int]) -> List[int]:
#         runningSum = []
#         tmp = 0
#         for num in nums:
#             tmp += num
#             runningSum.append(tmp)
        
#         return runningSum

class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:
        rSum = []
        sum = 0
        for num in nums:
            sum += num
            rSum.append(sum)
        
        return rSum