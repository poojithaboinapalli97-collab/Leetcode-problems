class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left=0
        s=0
        mini=float('inf')
        for r in range(len(nums)):
            s+=nums[r]
            while s>=target:
                mini=min(mini,r-left+1)
                s-=nums[left]
                left+=1
        return 0 if mini==float('inf')else mini
        