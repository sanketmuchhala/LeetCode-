class Solution:
    def maxWeight(self, pizzas: List[int]) -> int:
        pizzas.sort(reverse=True)
        n = len(pizzas)
        total_weight = 0
        for i in range (n//4):
            total_weight+=pizzas[i*2]
            total_weight+=pizzas[i*2+1]
        return total_weight