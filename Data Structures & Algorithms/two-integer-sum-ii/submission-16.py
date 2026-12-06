class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        numcount = {}
        for num in list(set(numbers)):
            numcount[num] = numbers.count(num)

        for num in numcount:
            if target - num == num and numcount[num] > 1:
                i = numbers.index(num) + 1
                j = numbers.index(num, i) + 1
                return sorted([i, j])
            elif target - num != num and target - num in numcount:
                i = numbers.index(num) + 1
                j = numbers.index(target - num) + 1
                return sorted([i, j])
        

