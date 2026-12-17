class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #prices = []

        maxProfit = 0

        for i in range(0, len(prices) - 1):
            for j in range(i + 1, len(prices)):
                price1 = prices[i]
                price2 = prices[j]

                netProfit = price2 - price1
                if netProfit > maxProfit:
                    maxProfit = netProfit

        return maxProfit