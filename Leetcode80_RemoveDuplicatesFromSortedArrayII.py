# Leetcode80_Remove Duplicates From Sorted Array-II
# Level-Medium
# Time Complexity: O(n)
# Space Cpmplexity:O(1)
class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        if(len(nums)<=2):
            return len(nums)
        l=2
        for r in range(2,len(nums)):
            if(nums[r]!=nums[l-2]):
                nums[l]=nums[r]
                l+=1
                
        print(nums)
        return l
