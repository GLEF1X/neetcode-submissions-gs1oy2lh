class Solution:
    def hammingWeight(self, n: int) -> int:
        numOfZeroes = 0
        while n > 0:
            numOfZeroes += n & 1
            n >>= 1
        
        return numOfZeroes