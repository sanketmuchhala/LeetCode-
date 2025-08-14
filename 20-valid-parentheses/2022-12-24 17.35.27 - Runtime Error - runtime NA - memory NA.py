class Solution(object):
    def isValid(self, s):
        for char2 in s:
            if char2 != ")" and char1 == '(': return False
            elif char2 != "}" and char1 == '{': return False
            elif char2 != "]" and char1 == '[': return False
            elif not stack: return False
        if stack: return False
        return True