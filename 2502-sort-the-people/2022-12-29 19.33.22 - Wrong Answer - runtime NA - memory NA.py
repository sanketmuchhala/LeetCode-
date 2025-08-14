class Solution(object):
    def sortPeople(self, names, heights):
        """
        :type names: List[str]
        :type heights: List[int]
        :rtype: List[str]
        """
        persons = {}
        for i in range(len(names)):
            persons[names[i]] = heights[i]
        # print(persons)
        x = dict(sorted(persons.items(), key = lambda x: x[1], reverse = False))
        # print(x)
        return (list(x.keys()))