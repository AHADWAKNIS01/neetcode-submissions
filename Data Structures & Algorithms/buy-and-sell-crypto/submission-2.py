class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #better solution:
        n=len(prices)
        prefix=[0]*n
        prefix[0]=prices[0]
        max_profit=0
        for i in range(1,n):
            prefix[i]=min(prefix[i-1],prices[i])

        for j in range(n):
            profit=prices[j]-prefix[j]

            max_profit=max(max_profit,profit)

        return max_profit



