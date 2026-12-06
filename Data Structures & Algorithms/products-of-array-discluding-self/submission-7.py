class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        hashmap = {}
        for num in nums:
            if num in hashmap:
                hashmap[num] = hashmap[num] + 1
            else:
                hashmap[num] = 1
        
        output = []
        for num in nums:
            temp_hashmap = hashmap.copy()
            temp_hashmap[num] -= 1
            temp_prod = 1
            for key, val in zip(temp_hashmap.keys(), temp_hashmap.values()):
                temp_prod *= key**val
            output.append(temp_prod)
        return output

        