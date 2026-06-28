#TimeComplexity-o(n)
# Strategy- Prefix Sum- Running Prefix
# prefix[i] = nums[i] + prefix[i - 1]

class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:
        prefix=[0]*len(nums)
        prefix[0]=nums[0]
        for i in range(1,len(nums)):
            prefix[i]=nums[i]+prefix[i-1]
        return prefix
        
