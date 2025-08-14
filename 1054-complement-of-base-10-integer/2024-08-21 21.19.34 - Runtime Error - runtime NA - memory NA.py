class Solution:
    def bitwiseComplement(self, no: int) -> int:
        no = bin(num)[2:]
        s = ''
        for i in no:
            if i == '0': s+='1'
            else: s+='0'
        return int(s,2)