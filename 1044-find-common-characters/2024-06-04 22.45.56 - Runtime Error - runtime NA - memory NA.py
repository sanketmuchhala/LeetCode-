def common_chars(words):
    common = sorted(list(words[0]))
    for word in words:
        word = sorted(list(word))
        lp = 0
        rp = 0
        len_common = len(common)
        new_common = []
        while lp < len_common and rp < len(word):
            if common[lp] == word[rp]:
                new_common.append(word[rp])
                lp += 1
                rp += 1
            else:
                if common[lp] < word[rp]:
                    lp += 1
                else:
                    rp += 1
        common = new_common
    return common

# Example usage:
words = ["bella", "label", "roller"]
print(common_chars(words))  # Output: ['e', 'l', 'l']