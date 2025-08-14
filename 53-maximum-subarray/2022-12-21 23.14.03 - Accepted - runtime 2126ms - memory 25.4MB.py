class Solution(object):
    def maxSubArray(self, nums):
        dp = []
        dp.append(nums[0])
        # print('This is dp variable',dp)
        cls = dp[0]
        for i in range(1, len(nums)):
            print(dp[i-1] + nums[i], nums[i])
            dp.append(max(dp[i-1] + nums[i], nums[i]))
            # print('Current largest sum',cls)
            if dp[i] > cls:
                cls = dp[i]
        return cls