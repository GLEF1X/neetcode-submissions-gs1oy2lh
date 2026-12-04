class Solution:
    def search(self, nums: List[int], target: int) -> int:
        L, R = 0, len(nums) - 1

        while L <= R:
            mid = L + ((R - L) // 2)
            probe = nums[mid]

            if probe == target:
                return mid
            # normal sorted array or rotated
            elif (target >= nums[L] and target <= probe) or (nums[L] > probe and (target >= nums[L] or target < probe) and L != mid - 1):
                R = mid - 1
            # or: still in rotated portion
            elif target <= nums[R] or (probe > nums[L] and target > probe):
                L = mid + 1
            else:
                R = mid - 1
        
        return -1