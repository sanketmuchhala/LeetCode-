class Solution(object):
    def groupAnagrams(self, strs):
        def isAnagram(s, t):
            if len(s)!=len(t):
                return False
            return sorted(s)==sorted(t)
        l = []
        for i in range (len(strs)-1):
            for j in range(i,len(strs)):
                if isAnagram(strs[i],strs[j]):
                    l.append(strs[i].append(strs[j]))
                else:
                    l.append(strs[i])
        print(l)
        