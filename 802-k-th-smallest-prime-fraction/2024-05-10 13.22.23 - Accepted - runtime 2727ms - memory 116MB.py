class Solution:
    def kthSmallestPrimeFraction(self, arr: List[int], k: int) -> List[int]:
        ratios = []
        for i in range(len(arr)):
            for j in range(i+1,len(arr)):
                ratios.append([arr[i]/arr[j],[arr[i],arr[j]]])
        ratios.sort()
        # print(k,ratios)
        return ratios[k-1][1]
        # print(ratios[k])