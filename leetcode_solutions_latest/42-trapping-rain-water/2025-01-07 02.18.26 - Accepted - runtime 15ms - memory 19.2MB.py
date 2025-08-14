class Solution:
    def trap(self, height: List[int]) -> int:
        sum, i, j = 0, 0, len(height) - 1
        lmax, rmax = height[0], height[j]
        while i < j:
            if lmax <= rmax:
                sum += lmax - height[i]
                i+=1
                lmax = max(lmax,height[i])
            else:
                sum += rmax - height[j]
                j-=1
                rmax = max(rmax,height[j])
        return sum