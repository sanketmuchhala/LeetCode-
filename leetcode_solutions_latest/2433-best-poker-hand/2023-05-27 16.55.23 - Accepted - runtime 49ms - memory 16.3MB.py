class Solution:
    def bestHand(self, ranks: List[int], suits: List[str]) -> str:
        if suits.count(suits[0]) == 5:
            return "Flush"
        result = 0
        for i in ranks:
            if ranks.count(i) >= 3:
                return "Three of a Kind"
            elif ranks.count(i) == 2:
                result = 2
        return "Pair" if result == 2 else "High Card"