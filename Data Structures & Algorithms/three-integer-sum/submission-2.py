class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        triplets = []
        count = {}

        for num in nums:
            if num in count:
                count[num] = count[num] + 1
            else:
                count[num] = 1
        
        if 0 in count and count[0] >= 3:
            triplets.append([0, 0, 0])

        numset = list(count.keys())

        for i, num in enumerate(numset):
            if num != 0 and -num in count and 0 in count:
                triplet = sorted([-num, 0, num])
                if triplet not in triplets:
                    triplets.append(triplet)
            
            if num != 0 and count[num] >= 2 and -2*num in count:
                triplet = sorted([num, num, -2*num])
                if triplet not in triplets:
                    triplets.append(triplet)

            for j in range(i + 1, len(numset)):
                k = -(numset[i] + numset[j])
                if k in count and k != numset[i] and k != numset[j]:
                    triplet = sorted([numset[i], numset[j], k])
                    if triplet not in triplets:
                        triplets.append(triplet)
        return triplets
