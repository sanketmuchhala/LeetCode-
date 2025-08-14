class Solution:
    def maximumHappinessSum(self, happiness: List[int], k: int) -> int:
        # happiness.sort()
        for i in range(k):
            max = happiness.pop()
            for j in happiness:
                j = j-1
        return max