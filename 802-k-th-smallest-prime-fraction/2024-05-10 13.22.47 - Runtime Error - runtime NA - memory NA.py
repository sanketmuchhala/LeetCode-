class Solution:
    def kthSmallestPrimeFraction(self, arr: List[int], k: int) -> List[int]:
        ratios = []
        for i in range(len(arr)):
            for j in range(i+1,len(arr)):
                ratios.append([arr[i]/arr[j],[arr[i],arr[j]])
        ratios.sort()
        print(ratios)
        for i in range(len(arr)):
            for j in range(i+1,len(arr)):
                if arr[i]/arr[j]==ratios[k-1]:   
                    return [arr[i],arr[j]]