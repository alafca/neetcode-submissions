class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        count = {}

        for num in nums:
            if num in count:
                count.update({num: count[num]+1})

            else:
                count.update({num: 1})
        
        sorted_count = dict(sorted(count.items(), key=lambda item: item[1], reverse=True))

        return list(sorted_count.keys())[:k]

            