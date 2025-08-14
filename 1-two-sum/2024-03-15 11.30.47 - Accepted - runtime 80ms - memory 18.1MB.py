class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        new_nums = []
        for idx in range(len(nums)):
            new_nums.append((nums[idx],idx))
        

        new_nums.sort(key=lambda item: item[0])

        max_part = int(target/2)

        end = 1
        while(new_nums[end][0] < max_part):
            end += 1

        if (end+1 < len(nums)):
            if new_nums[end][0] + new_nums[end+1][0] == target:
                return [new_nums[end][1],new_nums[end+1][1]]

        
        part_a = new_nums[0:end]
        part_b = new_nums[end:]

        for idx_a in range(len(part_a)):     
            if (part_a[idx_a][0] + part_b[-1][0]) < target:
                continue      
            for idx_b in range(len(part_b)):
                comp = part_a[idx_a][0] + part_b[idx_b][0]
                if comp > target:
                    break
                
                if comp == target:
                    return [part_a[idx_a][1],part_b[idx_b][1]]
        
            

