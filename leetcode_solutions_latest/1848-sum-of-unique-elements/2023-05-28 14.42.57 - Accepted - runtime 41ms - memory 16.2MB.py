class Solution:
    def sumOfUnique(self, nums: List[int]) -> int:
        uesum = 0 
        ue = {}
        for num in nums:
            if num not in ue:
                uesum += num
                ue[num] = 1
            elif num in ue:
                if ue[num] == 1:
                    uesum -= num
                ue[num] += 1

        return uesum