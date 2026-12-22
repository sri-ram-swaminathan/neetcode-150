class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # I want to do this in O(n) time and that means I look at each element once 
        # I can actually do it in O(nlogn) time through sorting and set operations 
        
        # Keep a track of elements seen and traverse through full list, if element seen before break 
        flag = False 
        seen = []
        for i in nums:
            if i not in seen:
                seen.append(i)
            else:
                flag = True
        return flag 