class Solution:
    def countBits(self, n: int) -> List[int]:
        #brute force approach :basically first we find binary then count 1 then append it 
        count=0
        ans=[]
        for i in range(n+1):
            count=bin(i).count("1")
            ans.append(count)

        return ans

        