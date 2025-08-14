class Solution:
    def minOperations(self, logs: List[str]) -> int:
        steps = 0
        for log in logs:
            if log == "../":
                if steps > 0:     steps -= 1
            if log[0] != ".":
                steps += 1
        return steps