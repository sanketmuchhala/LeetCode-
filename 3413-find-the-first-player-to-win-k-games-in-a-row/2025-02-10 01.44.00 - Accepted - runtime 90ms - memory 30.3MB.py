from typing import List
from collections import deque

class Solution:
    def findWinningPlayer(self, skills: List[int], k: int) -> int:
        n = len(skills)
        queue = deque(range(1, n)) 
        ele = 0
        w = 0 
        
        while True:
            num = queue.popleft()
            if skills[num] < skills[ele]:
                w += 1 
                queue.append(num)  
            else:
                w = 1  
                queue.append(ele)  
                ele = num  
                
            if w == k or w >= n - 1:
                return ele
        return 1