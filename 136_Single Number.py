# Given a non-empty array of integers nums, every element appears twice except for one. Find that single one.
# You must implement a solution with a linear runtime complexity and use only constant extra space.


class Solution(object):
    def singleNumber(self, nums):
        single_number = 0
        for num in nums:
            single_number ^= num  
        return single_number
    
    
obj = Solution()
print(obj.singleNumber([6, 7, 8, 7, 6]))  # Output → 8
print(obj.singleNumber([2, 2, 1]))        # Output → 1
print(obj.singleNumber([4, 1, 2, 1, 2]))  # Output → 4



'''
6 ^ 6 ^ 7 ^ 7 ^ 8
= (6 ^ 6) ^ (7 ^ 7) ^ 8
= 0 ^ 0 ^ 8
= 8
'''