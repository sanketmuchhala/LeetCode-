import numpy as np

class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        arr = np.array(nums)
        return np.column_stack((arr[:n], arr[n:])).flatten().tolist()
