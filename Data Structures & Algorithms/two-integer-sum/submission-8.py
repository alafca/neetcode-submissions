class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i, num in enumerate(nums):
            if (target - num) in nums and target - num != num:
                return [i, nums.index(target - num)]
            elif (target - num) in nums and target - num == num:
                try:
                    return [i, nums.index(target - num, i+1)]
                except ValueError:
                    continue