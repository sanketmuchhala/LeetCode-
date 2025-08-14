class Solution(object):
    def threeSum(self,nums):
        nums.sort()
        ls = []
        for i in range (len(nums)):
            for j in range (i+1, len(nums)):
                for k in range (j+1, len(nums)):
                    # print([nums[i],nums[j],nums[k]])
                    if nums[i] + nums[j] + nums[k] == 0 and [nums[i],nums[j],nums[k]] not in ls:
                        ls.append([nums[i],nums[j],nums[k]])
        return(ls)