class Solution:
    def hasSpecialSubstring(self, s: str, k: int) -> bool:
        n = len(s)
        for i in range(n-k+1):
            if all(s[i] == s[i+j] for j in range(k)):
                if i>0 and s[i-1] == s[i]:
                    continue
                if i+k<n and s[i+k] == s[i]:
                    continue
                return True
        return False