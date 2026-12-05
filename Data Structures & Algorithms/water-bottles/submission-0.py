class Solution:
    def numWaterBottles(self, numBottles: int, numExchange: int) -> int:
        drinks = numBottles
        numEmpty = numBottles
        numFilled = 0
        while numEmpty >= numExchange:
            numFilled = numEmpty // numExchange
            numEmpty -= numExchange*numFilled
            drinks += numFilled
            numEmpty += numFilled
        
        return drinks