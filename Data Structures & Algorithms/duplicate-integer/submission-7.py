class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        numhash = {}
        for num in nums:
            if num in numhash:
                # numhash[num] += 1
                return True
            else:
                numhash[num] = 1
        
        return False