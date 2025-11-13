# Given a binary array nums, return the maximum number of consecutive 1's in the array.









class Solution:
    def findMaxConsecutiveOnes(self, nums):
        max_count = 0   
        current_count = 0 

        for num in nums:
            if num == 1:
                current_count += 1
                max_count = max(max_count, current_count)
            else:
                current_count = 0  

        return max_count
    
    
    
class Solution1:
    def findMaxConsecutiveOnes(self, nums):
        return max(map(len, ''.join(map(str, nums)).split('0')))
    
    
obj = Solution()
print(obj.findMaxConsecutiveOnes([1,1,0,1,1,1]))  # Output: 3
print(obj.findMaxConsecutiveOnes([1,0,1,1,0,1]))  # Output: 2
print(obj.findMaxConsecutiveOnes([0,0,0]))        # Output: 0

obj = Solution1()
print(obj.findMaxConsecutiveOnes([1,1,0,1,1,1]))  # Output: 3
print(obj.findMaxConsecutiveOnes([1,0,1,1,0,1]))  # Output: 2
print(obj.findMaxConsecutiveOnes([0,0,0]))        # Output: 0
    

