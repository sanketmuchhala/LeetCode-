class Solution(object):
    def removeElement(self, nums, val):
        num = [value for value in nums if value != val]
        return len(num)