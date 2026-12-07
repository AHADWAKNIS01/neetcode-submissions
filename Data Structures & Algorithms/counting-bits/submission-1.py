class Solution:
    def countBits(self, n: int) -> List[int]:
        #better approach:
        #use this formula to count the number of 1's Brian Kernighan's algorithm of each number
        ans=[]
        for i in range(n+1):
            num=i
            count=0
            while num!=0:
                num=num&(num-1)
                count+=1
            ans.append(count)

        return ans
        