#TimeComplexity-O(n)
# Follow Simple Strategy- Prefix Sum
# rightsum = totalsum - leftsum - nums[i]

class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        totalsum=sum(nums)
        leftsum=0
        for i in range(0,len(nums)):
            rightsum=totalsum-leftsum-nums[i]
            if(leftsum==rightsum):
                return i
            leftsum+=nums[i]
        return -1
        
