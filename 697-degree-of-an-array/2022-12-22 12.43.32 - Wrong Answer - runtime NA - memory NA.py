class Solution(object):
    def findShortestSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        dict = {}
        for ele in nums:
            dict[ele] = dict.get(ele,0)+1
        print(dict)
        return max(dict, key=dict.get)


               