class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        helper = {}
        for i,n in enumerate(nums):
            if target-n in helper:
                return [helper[target-n], i]
            else:
                helper[n] = i
        
        return []