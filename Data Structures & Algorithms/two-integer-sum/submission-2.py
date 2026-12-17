class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        requiredNums = dict()
        for i in range(len(nums)):
            if nums[i] in requiredNums:
                return [requiredNums[nums[i]], i]
            requiredNums[target - nums[i]] = i