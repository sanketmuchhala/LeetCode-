class Solution:
    def averageWaitingTime(self, customers: List[List[int]]) -> float:
        available_time = 0
        wait = 0

        for arrival,t in customers:
            available_time = max(available_time, arrival) + t
            wait += available_time - arrival 

        return wait/len(customers)