class Solution(object):
    def addToArrayForm(self, num, k):
        num=''
        for i in digits:
            num+=str(i)
        num = str(int(num)+k)
        print(num)
        ans = []
        for i in num:
            ans.append(int(i))
        return ans