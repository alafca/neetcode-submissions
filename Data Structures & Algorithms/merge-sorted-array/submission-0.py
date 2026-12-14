class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        
        del nums1[m:]
        
        # print(nums1)

        for i in range(n):
            nums1.append(nums2[i])
        
        # print(nums1)
        
        for i in range(m, m+n):
            # print(i)
            while i-1 >= 0 and nums1[i] < nums1[i-1]:
                tmp = nums1[i]
                nums1[i] = nums1[i-1]
                nums1[i-1] = tmp
                i -= 1
        

        