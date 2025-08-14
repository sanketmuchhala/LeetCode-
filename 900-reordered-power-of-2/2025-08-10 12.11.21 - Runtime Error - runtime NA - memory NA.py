class Solution:
    def reorderedPowerOf2(self, n: int) -> bool:
        count = collections.Counter(str(N))
        return any(count == collections.Counter(str(1<<b)))
            for b in xxrange(31))