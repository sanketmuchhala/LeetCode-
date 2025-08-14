class Solution:
    def minDays(self, bloomDay: List[int], m: int, k: int) -> int:
        def possible(bloomDay,day,m,k):
            n = len(bloomDay)
            c,b = 0,0
            for i in range(n):
                if bloomDay[i] <= day:
                    c += 1
                else:
                    b = c//k
                    c = 0
            b = c//k
            return b>=m

        l,r = min(bloomDay),max(bloomDay)
        for i in range(l,r):
            if possible(bloomDay,i,m,k): return i
        return -1
