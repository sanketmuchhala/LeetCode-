class Solution:
    def makePrefSumNonNegative(self, nums: List[int]) -> int:
        operation_cnt = 0
        min_heap = []
        cur = 0
        for val in nums:
            if val < 0:
                # save it as candidate
                heapq.heappush(min_heap, val)
            cur += val

            if cur < 0:
                best_option = heapq.heappop(min_heap)
                cur -= best_option
                operation_cnt += 1
        
        return operation_cnt