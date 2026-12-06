class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        sorted_nums = list(sorted(set(nums), key=int))

        max_lengths = [1]

        j = 0

        for i in range(1, len(sorted_nums)):
            if abs(sorted_nums[i] - sorted_nums[i-1]) == 1:
                max_lengths[j] = max_lengths[j] + 1
            else:
                max_lengths.append(1)
                j +=1
        
        return max(sorted(max_lengths, key=int))

        