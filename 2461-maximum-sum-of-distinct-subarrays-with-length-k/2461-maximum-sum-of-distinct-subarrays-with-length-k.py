class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        s=0
        freq={}
        maxi=0
        for i in range(k):
            s=s+nums[i]
            freq[nums[i]]=freq.get(nums[i],0)+1
        if len(freq)==k:
            maxi=s
        for i in range(k,len(nums)):
            s=s+nums[i]-nums[i-k]
            freq[nums[i]]=freq.get(nums[i],0)+1
            freq[nums[i-k]]=freq.get(nums[i-k],0)-1
            if freq[nums[i-k]]==0:
                del freq[nums[i-k]]
            if len(freq)==k:
                maxi=max(maxi,s)
        return maxi       