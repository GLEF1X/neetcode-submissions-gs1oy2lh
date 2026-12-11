class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        seq = 0
        nums.sort()
        # 3,0,1

        for num in nums:
            if num != seq:
                return seq

            seq += 1
        
        return seq