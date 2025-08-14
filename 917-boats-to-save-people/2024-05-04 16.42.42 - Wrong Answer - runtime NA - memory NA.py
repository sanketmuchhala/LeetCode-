class Solution:
    def numRescueBoats(self, people, limit):
        people.sort()
        num_boats = 0
        boarded = [False] * len(people)
        for i in range(len(people)):
            if not boarded[i]:
                boarded[i] = True
                current_weight = people[i]
                num_boats += 1
                
                for j in range(i+1, len(people)):
                    if not boarded[j] and current_weight + people[j] <= limit:
                        boarded[j] = True
                        break
        
        return num_boats

