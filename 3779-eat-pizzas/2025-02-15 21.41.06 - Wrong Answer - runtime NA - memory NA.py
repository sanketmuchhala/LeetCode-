class Solution:
    def maxWeight(self, pizzas: List[int]) -> int:
        pizzas.sort()
        total_weight = 0
        day = 1
        for i in range(len(pizzas)//4):
            group = pizzas[i*4:(i+1)*4]
            if day%2==1:
                total_weight += group[-1]
            else:
                total_weight += group[-2]
            day += 1
        return total_weight