class Solution(object):
    def addToArrayForm(self, num, k):
        n=''
        for i in num:
            n+=str(i)
        n = str(int(n)+k)
        print(n)
        ans = []
        for i in n:
            ans.append(int(i))
        print(ans)