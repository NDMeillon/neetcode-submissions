class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        countVal = nums.count(val)
        for i in range(countVal):
            idx = nums.index(val)
            nums.pop(idx)
        return len(nums)