class Solution:
    def countBits(self, n: int) -> List[int]:
        numOfBitsArr = []
        for i in range(0, n+1):
            numOfBits = 0x0
            k = i
            while k > 0:
                numOfBits += k & 1
                k >>= 1
            
            numOfBitsArr.append(numOfBits)
        
        return numOfBitsArr
