class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        val = -1
        valDict = {}
        curr = nums
        for item in nums:
            valDict[item] = 1 + valDict.get(item, 0)
            if valDict[item] > 1:
                return item
        