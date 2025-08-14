class Solution:
    def canMakeArithmeticProgression(self, arr: List[int]) -> bool:
        arr.sort()
        d0, d1 = arr[1]=arr[0], arr[1]=arr[0]
        for i in range (len(arr)-1):
            d1 = arr[i] - arr[i+1]
        return d0!=d1