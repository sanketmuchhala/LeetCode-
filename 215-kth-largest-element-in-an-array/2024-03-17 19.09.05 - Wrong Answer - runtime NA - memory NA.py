class Solution(object):
    def findKthLargest(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        count = {}
        for i in reversed(range(min(nums), max(nums)+1)):
            count[i]=0
        for num in nums:
            count[num]+=1

        for val, f in count.items():
            if k > f:
                k-=f
                continue
            else:
                return val