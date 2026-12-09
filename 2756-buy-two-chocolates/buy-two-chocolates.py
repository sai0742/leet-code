class Solution:
    def buyChoco(self, prices: List[int], money: int) -> int:

        k = sorted(prices)
        total = k[0] + k[1]

        if(total <= money):
            return money-total
        else:
            return money
