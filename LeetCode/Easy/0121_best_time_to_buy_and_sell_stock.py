
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_price = float('inf')
        max_profit = 0

        for price in prices:
            if price < min_price:
                min_price = price

            profit = price - min_price

            if profit > max_profit:
                max_profit = profit

        return max_profit


# Local testing
solution = Solution()

print(solution.maxProfit([7, 1, 5, 3, 6, 4]))  # 5
print(solution.maxProfit([7, 6, 4, 3, 1]))     # 0
