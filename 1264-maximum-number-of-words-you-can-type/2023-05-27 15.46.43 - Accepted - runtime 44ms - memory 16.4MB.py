class Solution:
    def canBeTypedWords(self, text: str, brokenLetters: str) -> int:
        ans = 0
        
        for i in text.split(" "):
            for j in i:
                if j in brokenLetters:
                    ans -= 1
                    break
            ans += 1

        return ans