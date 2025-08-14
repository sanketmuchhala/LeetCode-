class Solution:
    def average(self, salary: List[int]) -> float:
        salary.sort()
        return (sum(salary[1:len(salary)]/len(salary)-2))