class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        n = len(nums)
        for i in range(n):
            diff = target - nums[i]
            if diff not in seen:
                seen[nums[i]] = i
            else:
                return [seen[diff], i]
