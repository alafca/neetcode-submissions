class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        if 1 not in set(nums):
            return 0
            
        max_count = 1
        count = 1

        for i in range(len(nums) - 1):
            if nums[i] == 1 and nums[i+1] == 1:
                count+=1
                if count > max_count:
                    max_count = count
            elif nums[i] == 1 and nums[i+1] == 0:
                count = 1
        
        return max_count