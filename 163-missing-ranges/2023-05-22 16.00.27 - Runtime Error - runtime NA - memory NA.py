class Solution:
    def findMissingRanges(lower: int, upper: int, nums: List[int]) -> List[str]:
        missing_ranges = []
        start = lower

        for num in nums:
            if num > start:
                missing_ranges.append(getRange(start, num - 1))
            start = num + 1

        if start <= upper:
            missing_ranges.append(getRange(start, upper))

        return missing_ranges

    def getRange(start: int, end: int) -> str:
        if start == end:
            return str(start)
        else:
            return str(start) + "->" + str(end)
