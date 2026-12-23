class Solution:
    def corpFlightBookings(self, bookings: list[list[int]], n: int) -> list[int]:
        ans=[0]*(n+1)
        for f,l,s in bookings:
            ans[f-1]+=s
            ans[l]-=s
        for i in range(1,n+1):
            ans[i]=ans[i-1]+ans[i]
        return ans[:n]
        
        