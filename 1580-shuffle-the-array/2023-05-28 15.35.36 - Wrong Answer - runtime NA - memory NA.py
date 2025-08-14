import numpy as np

class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        arr = np.array(nums)
        return list(np.concatenate((arr[:n], arr[n:])))
