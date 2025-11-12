# Given an integer array nums, return true if any value appears at least twice in the array, and return false if every element is distinct.



class Solution(object):
    def containsDuplicate(self, nums):
        if len(nums) != len(set(nums)):
            return True
        else:
            return False
        
obj = Solution()
print(obj.containsDuplicate([1, 2, 3, 1]))  # True
print(obj.containsDuplicate([1, 2, 3, 4]))  # False
print(obj.containsDuplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]))  # True
        