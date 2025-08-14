class Solution(object):
    def generate(self, numRows):
        pt = []
        for i in range(numRows):
            tmp = str(11**i)
            pt.append([int(x) for x in tmp])
        return pt