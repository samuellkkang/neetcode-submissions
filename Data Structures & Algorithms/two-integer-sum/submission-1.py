class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        firstVal = {}
        
        for i, num in enumerate(nums):
            newTarget = target - num
            if newTarget in firstVal:
                return [firstVal[newTarget], i]
            else:
                firstVal[num] = i