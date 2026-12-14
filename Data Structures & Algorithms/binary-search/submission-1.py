class Solution:
    def search(self, nums: List[int], target: int) -> int:
        L = 0
        R = len(nums) - 1

        while L <= R:
            midpoint = (L+R) // 2

            if target < nums[midpoint]:
                R = midpoint - 1
            elif target > nums[midpoint]:
                L = midpoint + 1
            else:
                return midpoint
        
        return -1