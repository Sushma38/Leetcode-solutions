class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        # Do not return anything, modify nums1 in-place instead
        p1=m-1
        p2=n-1
        p=m+n-1
        while p1>=0 and p2>=0:
            if(nums1[p1]>nums2[p2]):
                nums1[p]=nums1[p1]
                p1-=1   
            else:
                nums1[p]=nums2[p2]
                p2-=1
            p-=1
        while p2>=0:
            nums1[p]=nums2[p2]
            p2-=1
            p-=1    
        print(nums1)
        return nums1


# Time Complexity: O(m + n)
# Approach:
# Used the Three Pointer Technique.
# Started from the end of both arrays to avoid overwriting elements in nums1.
# Compared the largest remaining elements from nums1 and nums2.
# Placed the larger element at the last available position.
# Moved pointers accordingly.
# Added a final loop to copy any remaining elements from nums2.


        
            
