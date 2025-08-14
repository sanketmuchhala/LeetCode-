class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        dp = [[1] * numRows for _ in range(numRows)]
 
        if numRows == 0:
            return []
        if numRows == 1:
            return[[1]]
        for i in range(2,numRows):
            for j in range(1,i):
                dp[i][j] = dp[i-1][j-1] + dp[i-1][j]

        val = []
        for i in range(numRows):
            val.append(dp[i][:i+1])
        return val