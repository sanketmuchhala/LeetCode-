class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        a1 = nums[0:n]
        a2 = nums[n::]
        a3 = []
        for i in range (n):
            print(a1[i],a2[i])
            a3.append(a1[i])
            a3.append(a2[i])
        return a3
