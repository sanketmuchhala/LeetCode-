class Solution:
     def findMedianSortedArrays(self, a, b):

			l = len(a) + len(b)

			if l % 2:
				return self.get_median(a, b, l // 2)
			else:
				return (self.get_median(a, b, l // 2) + self.get_median(a, b, l // 2 - 1))  / 2
		