class Solution(object):
    def maximumWealth(self, accounts):
        tmp = []
        for customer in accounts:
            tmp.append(sum(customer))
        return max(tmp)