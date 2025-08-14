class Solution(object):
    def removeElement(self, nums, val):
        for i in nums:
            if i == val:
                nums.count(i)
                for j in range(nums.count(i)):
                    nums.remove(i)
        return len(nums)