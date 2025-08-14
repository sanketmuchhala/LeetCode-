class Solution:
    def hasGroupsSizeX(self, deck: List[int]) -> bool:
        return math.gcd(*set([deck.count(x) for x in set(deck)]))>1