class Solution:
    def maxWeight(self, pizzas: List[int]) -> int:
        pizzas.sort(reverse=True)
        total_weight = 0
        for i in range(0, len(pizzas), 4):
            total_weight += pizzas[i]     # Odd day (heaviest pizza in group)
            total_weight += pizzas[i+1]   # Even day (second heaviest pizza in group)
        return total_weight