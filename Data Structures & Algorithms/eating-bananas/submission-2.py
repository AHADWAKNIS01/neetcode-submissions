class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #better solution
        left=1
        right=max(piles)
        ans=0
        while left<=right:
            mid=(left+right)//2
            hours=0
            for pile in piles:
                hours+=(pile+mid-1)//mid
            #in this if we want the hours less then go left to right at the max pile as max pile will give u min hours and more nedd right to left
                if hours>h:
                    break
                    
            if hours<=h:
                ans=mid
                right=mid-1
                
            else:
                left=mid+1

        return ans

           