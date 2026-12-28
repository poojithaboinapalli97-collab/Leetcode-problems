class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        s=0
        for i in range(k):
            s=s+nums[i]
        maxi=s
        for i in range(k,len(nums)):
            s=s+nums[i]-nums[i-k]
            maxi=max(s,maxi)
        return maxi/k
        