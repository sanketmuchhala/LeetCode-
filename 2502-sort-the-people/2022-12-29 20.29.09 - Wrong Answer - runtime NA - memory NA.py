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
        x = sorted(persons.items(), key=lambda kv:(kv[1], kv[0]))
        x.reverse()
        tmp = []
        for i in range(len(x)):
            tmp.append(x[i][0])
        return (tmp)