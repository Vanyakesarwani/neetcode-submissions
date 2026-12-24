class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = prices[0]
        profit = 0
        for i in prices:
            if buy < i:
                profit += i - buy
            buy = i
        return profit