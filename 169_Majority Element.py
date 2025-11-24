# Given an array nums of size n, return the majority element.

# The majority element is the element that appears more than ⌊n / 2⌋ times. You may assume that the majority element always exists in the array.

class Solution:
    def majorityElement(self, nums):
        count = {}
        
        for n in nums:
            count[n] = count.get(n, 0) + 1
            if count[n] > len(nums) // 2:
                return n

obj = Solution()
print(obj.majorityElement([3,2,3]))   # Output: 3
print(obj.majorityElement([2,2,1,1,1,2,2]))  # Output: 2
# 