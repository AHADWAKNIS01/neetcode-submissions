class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #optimal approcah in this :we have to do min price find then with that price find the profit and then check with which would be best porfit 
        min_price=prices[0]
        max_profit=0
        profit=0

        for price in prices:
            min_price=min(min_price,price)
            profit=price-min_price
            max_profit=max(max_profit,profit)

        return max_profit