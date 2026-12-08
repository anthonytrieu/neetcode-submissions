class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # left and right pointer
        # both at prices[0] move left when r < l
        l = 0
        r = 1
        maxProfit = 0
        
        while r < len(prices):
            if prices[l] < prices[r]:
                profit = prices[r] - prices[l]
                maxProfit = max(maxProfit, profit)
            else:
                l = r
            r +=1
            
        return maxProfit

            
        