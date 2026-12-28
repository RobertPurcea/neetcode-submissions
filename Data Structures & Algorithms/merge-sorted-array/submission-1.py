class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        i, j, w = m - 1, n - 1, len(nums1) - 1

        while j >= 0:
            if i >= 0 and nums1[i] > nums2[j]:
                nums1[w] = nums1[i]
                i -= 1
            else:
                nums1[w] = nums2[j]
                j -= 1
            w -= 1

        # remaining elements

'''
[10,20,20,40,1,2] i = 0 j = -2
[1, 20, 20, 40, 10, 2] i = 1 j = -1
[1, 2, 20, 40, 10, 20] i = 1 j = None 

m = 4 n = 2
n = [1, 2]
[10,20,20,40,0,0]


'''