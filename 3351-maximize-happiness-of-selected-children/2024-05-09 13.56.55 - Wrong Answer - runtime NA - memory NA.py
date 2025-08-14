class Solution:
    def maximumHappinessSum(self, happiness: List[int], k: int) -> int:
        happiness.sort()
        hap = 0
        for i in range(k):
            max = happiness.pop()
            hap = hap+max
            for j in happiness:
                j = j-1
        return hap