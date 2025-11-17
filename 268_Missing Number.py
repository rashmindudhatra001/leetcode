# Given an array nums containing n distinct numbers in the range [0, n], return the only number in the range that is missing from the array.


class Solution:
    def missingNumber(self, nums):
        n = len(nums) #  =>   Finds how many numbers are in the list.
        expected_sum = n * (n + 1) // 2 # => This formula gives the sum of numbers from 0 to n. => Formula => 3 * 4 // 2 = 12 // 2 = 6.
        actual_sum = sum(nums) # =>Adds all numbers from the given list. => actual_sum = 3 + 0 + 1 = 4.
        return expected_sum - actual_sum # => Missing number = difference between what the sum SHOULD be and what it IS.


#other

class Solution1:
    def missingNumber(self, nums):
        n = len(nums)
        return n * (n + 1) // 2 - sum(nums)


obj = Solution()

print(obj.missingNumber([3, 0, 1]))   # Output: 2
print(obj.missingNumber([0, 1]))      # Output: 2
print(obj.missingNumber([9, 6, 4, 2, 3, 5, 7, 0, 1]))  # Output: 8
obj = Solution1()
print(obj.missingNumber([3, 0, 1]))   # Output: 2
print(obj.missingNumber([0, 1]))      # Output: 2
print(obj.missingNumber([9, 6, 4, 2, 3, 5, 7, 0, 1]))  # Output: 8
