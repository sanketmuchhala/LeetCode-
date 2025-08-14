class Solution(object):
    def hasGroupsSizeX(self, deck):
        """
        :type deck: List[int]
        :rtype: bool
        """
        card_counts = {}
        for card in deck:
            if card not in card_counts:
                card_counts[card] = 0
            card_counts[card] += 1

        # Check if the count of any card is not divisible by x
        for count in card_counts.values():
            if count % x != 0:
                return False

        return True