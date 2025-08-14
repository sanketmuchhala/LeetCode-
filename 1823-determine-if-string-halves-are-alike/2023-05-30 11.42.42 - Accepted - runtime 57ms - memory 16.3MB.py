class Solution:
    def halvesAreAlike(self, s: str) -> bool:
        s1,s2 = s[:len(s)//2],s[len(s)//2::]
        c1,c2 = 0,0
        for i in range (len(s1)):
            if s1[i] in ('a','e','i','o','u','A','E','I','O','U'):
                c1+=1
            if s2[i] in ('a','e','i','o','u','A','E','I','O','U'):
                c2+=1
        return c1==c2
