class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        counter = {}
        max_frequency = 0
        most_frequent_num = None

        for num in nums:
            if num in counter:
                counter[num] += 1
            else:
                counter[num] = 1

            if counter[num] > max_frequency:
                max_frequency = counter[num]
                most_frequent_num = num

        return most_frequent_num