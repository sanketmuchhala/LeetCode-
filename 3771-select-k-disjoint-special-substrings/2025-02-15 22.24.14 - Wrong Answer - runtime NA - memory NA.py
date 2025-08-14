class Solution(object):
    def maxSubstringLength(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: bool
        """
        k = 0
        if k > 26:
            return False
        freq={}
        for char in s:
            freq[char] = freq.get(char,0) + 1

        unique_chars = {char for char, count in freq.items() if count == 1}

        if len(unique_chars) < k:
            return False

        selected_substrings = 0
        used_chars = set()
        n = len(s)

        for i in range(n):
            if s[i] in unique_chars and s[i] not in used_chars:
                used_chars.add(s[i])
                selected_substrings += 1

                if selected_substrings == k:
                    return True

        return False