# 88. Merge Sorted Array
def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
    """
    Do not return anything, modify nums1 in-place instead.
    """
    last = m + n - 1
    # Start from the end of the list
    while m > 0 and n > 0:
        if nums1[m-1] > nums2[n-1]:
            nums1[last] = nums1[m-1]
            m -= 1
        else:
            nums1[last] = nums2[n-1]
            n -= 1
        last -= 1
        
    # Run for remaining of the numbers in list 2
    while n>0:
        nums1[last] = nums2[n-1]
        n, last = n - 1, last - 1