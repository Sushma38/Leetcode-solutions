# 3SUM_leetcode_problem
# Time Complexity: O(n²)
# Sorting
# Fixed Pointer + Two Pointer Technique
# Duplicate Handling
class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        res1=[]
        for i in range(0,len(nums)-2):
          # Duplicate elimination
            if(i>0 and nums[i]==nums[i-1]):
                continue
            l=i+1
            r=len(nums)-1
            while(l<r):
                res=nums[i]+nums[l]+nums[r]
                if(res<0):
                    l+=1
                elif(res>0):
                    r-=1
                else:
                    res1.append([nums[i],nums[l],nums[r]])
                    l+=1
                    r-=1
                  # Duplicate elimination
                    while(l<r and nums[l]==nums[l-1]):
                        l+=1
                    while(l<r and nums[r]==nums[r+1]):
                        r-=1
                
        
        return res1
        
