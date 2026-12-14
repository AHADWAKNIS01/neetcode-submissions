class Solution:
    def trap(self, height: List[int]) -> int:
        #better approach
        #prefix and suffix approach
        n=len(height)
        prefix=[0]*n
        suffix=[0]*n
        total=0
        prefix[0]=height[0]
        suffix[n-1]=height[n-1]
        for i in range(n):
            prefix[i]=max(prefix[i-1],height[i])

        for j in range(n-2,-1,-1):
            suffix[j]=max(suffix[j+1],height[j])

        for k in range(n):
            total+=min(prefix[k],suffix[k])-height[k]

        return total

        