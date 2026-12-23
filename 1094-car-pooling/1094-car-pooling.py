class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        ans=[0]*1001
        for p,f,t in trips:
            ans[f]+=p
            ans[t]-=p
        c=0
        for i in range(1001):
            c+=ans[i]
            if c>capacity:
                return False
        return True


        