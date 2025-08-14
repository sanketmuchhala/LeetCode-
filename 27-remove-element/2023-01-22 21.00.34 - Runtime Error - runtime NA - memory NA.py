class Solution(object):
    def removeElement(self, nums, val):
        # l = len(nums)
#     print(l)
        nums = [value for value in nums if value != val]
        # for j in range (len(nums),l):
        #     nums.append()
        return nums