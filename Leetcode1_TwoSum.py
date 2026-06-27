#Time Complexity: O(n)
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Stores the complement needed to reach the target
        # Key   -> Required complement
        # Value -> Index of the current element
        hash_map = {}

        for i in range(len(nums)):
            # If the current number is a complement we were waiting for,
            # return the stored index and the current index.
            if nums[i] in hash_map:
                return [hash_map[nums[i]], i]

            # Store the complement needed for the current number.
            hash_map[target - nums[i]] = i
