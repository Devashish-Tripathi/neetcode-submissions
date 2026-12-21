class Solution:
    def buyChoco(self, prices: List[int], money: int) -> int:
        prices.sort()
        val = money-prices[0]-prices[1]
        return val if val >= 0 else money