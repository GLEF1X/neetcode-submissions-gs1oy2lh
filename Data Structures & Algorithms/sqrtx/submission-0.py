class Solution:
    def mySqrt(self, x: int) -> int:
        target = x
        l, r = 1, x

        while l <= r:
            probe = (l + r)  // 2

            probeSq = probe * probe
            if probeSq == target:
                return probe
            elif probeSq > target:
                r = probe - 1
            else:
                l = probe + 1
        
        return r

