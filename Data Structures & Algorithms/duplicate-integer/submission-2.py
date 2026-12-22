class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        # O(n) solution by traversing once 
        '''
        seen = []
        flag = False 
        for i in nums:
            if i not in seen:
                seen.append(i)
            else:
                flag = True
        return flag 
        '''

        print(sorted(nums), list(set(nums)))
        # O(nlogn) solution by sorting 
        # (1) .sort() changes the original variable and does not return a new item 
        # (2) don't compare apples(lists) to oranges(sets)
        # (3) a set returns items in the order in which they are stored in memory, which is not order preserving 
        if sorted(nums) == sorted(list(set(nums))):
            return False 
        else:
            return True 

    