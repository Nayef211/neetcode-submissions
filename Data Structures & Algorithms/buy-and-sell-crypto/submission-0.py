class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """
        approach
        - brute force with nested for loops
        - single pass: track min so far, maxProfit\
        """
        cur_min = float("inf")
        max_profit = float("-inf")

        for i in range(len(prices)):
            cur_min = min(cur_min, prices[i])
            max_profit = max(max_profit, prices[i] - cur_min)

        return int(max_profit)