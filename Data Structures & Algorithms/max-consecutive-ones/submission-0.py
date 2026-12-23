class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        l = len(nums)
        mx = 0
        nu_mx = 0
        for i in range(l):
            if (nums[i] == 1):
                nu_mx = nu_mx+1
                if (nu_mx >= mx):
                    mx = nu_mx
            if (nums[i] == 0):
                nu_mx = 0
        return mx
        