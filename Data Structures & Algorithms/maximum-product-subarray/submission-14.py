class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # Subprolem def: M(i) = MPS(dp[i:])
        # Recurrence relation: M(i) = max(M(i + 1) * nums[i], M(i + 1))
        # Orig: max(M(j) for 0 <= j < i)
        # Base case: M(n) = 1
        # Topo: i,i-1,...,0

        # if M(i + 1) == 0 M(i)

        # [-3,0,-2]
        # [0,0,0,1] - MAX 
        # [-3,0,-2,1] - min
        n = len(nums)
        dp = [(0, 0)] * n
        dp[n - 1] = (nums[n-1], nums[n-1])
        global_max = nums[n-1]

        for i in range(n-2, -1,-1):
            max_ = max(dp[i+1][0] * nums[i], dp[i+1][1] * nums[i], nums[i])
            global_max = max(max_, global_max)
            dp[i] = (
                max_,
                min(dp[i+1][1] * nums[i], dp[i+1][0] * nums[i], nums[i])
            )
        
        return global_max
        # [2,4,-3,5]
        # [0,0,0,5,1]
        # [-120,-60,-15,5,1]