class Solution(object):
    def findSpecialInteger(self, arr):
        """
        :type arr: List[int]
        :rtype: int
        """
        l = len(arr)
        d = {x:arr.count(x) for x in arr}
        max = 0
        for no in d:
            if d[no] > l/4:
                max = no
        return max