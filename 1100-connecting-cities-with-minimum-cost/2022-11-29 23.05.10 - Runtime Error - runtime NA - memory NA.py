class Solution:
    def minimumCost(self, n: int, connections: List[List[int]]) -> int:
        mapp = dict()
        def parent(node,mapp):
            if node not in mapp:
                mapp[node] = node
                return node
            else:
                while mapp[node]!=node:
                    node = mapp[node]
                return node
        connections.sort(key=lambda v: (v[2]))
        total  = 0

        for a,b,cost in connections:
            p1,p2 = parent(a,mapp),parent(b,mapp)   
            if p1!=p2:
                N = N - 1
                mapp[p1] = p2
                total+=cost

        return total if N==1 else -1