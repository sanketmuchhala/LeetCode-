class Solution(object):
    def plusOne(self, digits):
            num=''
            for i in digits:
                num+=str(i)
            num = str(int(num)+1)
            print(num)
            ans = []
            for i in num:
                ans.append(int(i))
            return ans