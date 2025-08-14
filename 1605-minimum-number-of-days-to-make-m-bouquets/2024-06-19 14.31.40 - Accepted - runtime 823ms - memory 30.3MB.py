class Solution:
    def minDays(self, bloomDay: List[int], m: int, k: int) -> int:
        # def possible(bloomDay,day,m,k):
        #     c,b = 0,0
        #     for i in range(n):
        #         if bloomDay[i] <= day:
        #             c += 1
        #         else:
        #             b += c//k
        #             c = 0
        #     b += c//k
        #     return b>=m

        n = len(bloomDay)
        if m*k>n: return -1
        l,r = min(bloomDay),max(bloomDay)
        while l <= r:
            mid = (l+r)//2
            c,b = 0,0
            for i in range(n):
                if bloomDay[i] <= mid:
                    c += 1
                else:
                    b += c//k
                    c = 0
            b += c//k
            if (b>=m):
                r = mid-1
            else:
                l = mid+1
        return l
