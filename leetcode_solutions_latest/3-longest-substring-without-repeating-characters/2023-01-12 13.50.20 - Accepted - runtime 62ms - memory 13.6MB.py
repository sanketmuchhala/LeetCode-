class Solution(object):
    def lengthOfLongestSubstring(self, s):
        char_set = set()
        n = len(s)
        ans = i = j = 0
        while i < n and j < n:
            if s[j] not in char_set:
                char_set.add(s[j])
                ans = max(ans, j - i + 1)
                j += 1
            else:
                char_set.remove(s[i])
                i += 1
        return ans