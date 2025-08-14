class Solution:
    def isLongPressedName(self, name: str, typed: str) -> bool:
        typed_len, name_len = len(typed), len(name)
        i = 0
        for j in range(typed_len):
            if i < name_len and name[i] == typed[j]:
                i += 1
            elif j == 0 or typed[j] != typed[j - 1]:
                return False
        return i == name_len