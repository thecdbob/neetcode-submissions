class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        usedNums = set()
        for num in nums:
            if num in usedNums:
                return True
            else:
                usedNums.add(num)
        return False