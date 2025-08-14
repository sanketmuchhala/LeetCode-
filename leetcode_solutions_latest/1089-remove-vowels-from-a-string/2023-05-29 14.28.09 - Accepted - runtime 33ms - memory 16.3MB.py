class Solution:
    def removeVowels(self, s: str) -> str:
        output = ""
        for i in s:
            if i in ('a','e','i','o','u'):
                pass
            else:
                output+=i
        return output

# class Solution:
#     def removeVowels(self, s: str) -> str:
#         out = ''
#         vowel = ''
#         for i in s:
#             if i == 'a' or i == 'e' or i == 'i' or i == 'o' or i == 'u':
#                 None
#             else:
#                 out += i
#         return out
            