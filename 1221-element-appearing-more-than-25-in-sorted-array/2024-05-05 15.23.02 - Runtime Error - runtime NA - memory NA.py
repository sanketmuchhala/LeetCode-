class Solution(object):
    def findSpecialInteger(self, arr):
        """
        :type arr: List[int]
        :rtype: int
        """
        length = len(arr)
        counter = dict(int)
        for no in arr:
            counter[no] += 1
        print(counter)
        
