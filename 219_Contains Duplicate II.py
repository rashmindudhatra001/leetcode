# Given an integer array nums and an integer k, return true if there are two distinct indices i and j in the array such that nums[i] == nums[j] and abs(i - j) <= k.










class Solution:
    def containsNearbyDuplicate(self, nums, k):
        seen = {}   # store number → last index

        for i in range(len(nums)):
            if nums[i] in seen and i - seen[nums[i]] <= k:
                return True
            seen[nums[i]] = i

        return False

obj = Solution()
print(obj.containsNearbyDuplicate([1,2,3,1], 3))   # True
print(obj.containsNearbyDuplicate([1,0,1,1], 1))   # True
print(obj.containsNearbyDuplicate([1,2,3,1,2,3], 2)) # False
