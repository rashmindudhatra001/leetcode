# Given an array of integers nums, return the number of good pairs.
# A pair (i, j) is called good if nums[i] == nums[j] and i < j.

class Solution:
    def numIdenticalPairs(self, nums):
        count = 0  # Initialize good pair counter

        # Check every possible pair (i, j)
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                # If both numbers are equal and i < j, it's a good pair
                if nums[i] == nums[j]:
                    count += 1

        # Return the total number of good pairs
        return count

obj = Solution()
print(obj.numIdenticalPairs([1,2,3,1,1,3]))  # Output: 4
print(obj.numIdenticalPairs([1,1,1,1]))      # Output: 6












'''

1. Input: nums = [1,2,3,1,1,3]
Pairs that are good:
(0, 3) =>> nums[0] = 1, nums[3] = 1
(0, 4) =>> nums[0] = 1, nums[4] = 1
(3, 4) =>> nums[3] = 1, nums[4] = 1
(2, 5) =>> nums[2] = 3, nums[5] = 3
Total good pairs = 4


2. Input: nums = [1,1,1,1]
All pairs are good:
(0,1), (0,2), (0,3), (1,2), (1,3), (2,3)
 Total = 6
 
 
 
'''