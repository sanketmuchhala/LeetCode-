class Solution:
    def maxWeight(self, pizzas: List[int]) -> int:
        pizzas.sort()
        total_weight = 0
        left = 0
        right = len(pizzas) - 1
        day = 1

        while left+3 <= right:
            if day%2 == 1:
                total_weight += pizzas[right]
                right -= 1
                left += 3
            else:
                total_weight += pizzas[right-1]
                right-=2
                left += 2
            day+=1
        return total_weight