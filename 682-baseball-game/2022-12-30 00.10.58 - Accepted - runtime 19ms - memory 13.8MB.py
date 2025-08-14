class Solution(object):
    def calPoints(self, operations):
        stack = []
        for x in operations:
            if x == 'C':
                stack.pop()
            elif x == 'D':
                stack.append(2*stack[-1])
            elif x == '+':
                stack.append(stack[-1]+stack[-2])
            else:
                stack.append(int(x))
        return sum(stack)