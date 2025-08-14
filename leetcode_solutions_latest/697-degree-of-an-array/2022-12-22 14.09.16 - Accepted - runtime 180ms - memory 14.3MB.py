class Solution(object):
    def findShortestSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        left,right,dict = {},{},{}
        for i,ele in enumerate(nums):
            if ele not in left:
                left[ele] = i
            right[ele] = i
            dict[ele] = dict.get(ele,0)+1
        # print(dict)
        ans = len(nums)
        d = max(dict.values())
        for ele in dict:
            if dict[ele] == d:
                ans = min(ans,right[ele]-left[ele]+1)
        return(ans)

        


                