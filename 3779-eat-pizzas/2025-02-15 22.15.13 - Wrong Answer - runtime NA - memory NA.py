class Solution(object):
    def maxWeight(self, pizzas):
        """
        :type pizzas: List[int]
        :rtype: int
        """
        pizzas.sort()
        total_weight=0
        n=len(pizzas)
        for i in range(n//4):
            W = pizzas[4*i]
            X = pizzas[4*i+1]
            Y = pizzas[4*i+2]
            Z = pizzas[4*i+3]

            if i%2==0:
                total_weight+=Z
            else:
                total_weight+=Y
        return total_weight       