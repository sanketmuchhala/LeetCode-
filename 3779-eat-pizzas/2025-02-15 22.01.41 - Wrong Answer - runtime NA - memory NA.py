class Solution:
    def maxWeight(self, pizzas: List[int]) -> int:
        pizzas.sort(reverse=True)
        total_weight = 0
        for i in range (0,len(pizzas),4):
            total_weight+=pizzas[i]
            total_weight+=pizzas[i+1]
        return total_weight