class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        bus_start_point = min([x[0] for x in h])
        bus_end_point = max([x[1] for x in h])
        additional_seats = 0
        for i in range(bus_start_point , bus_end_point + 1):
            for route in h:
                if route[0] == i:
                    if k <=0:
                        additional_seats += 1
                        k = k + 1
                    else:
                        k-=1
                if route[1] == i:
                    k+=1
        return additional_seats