# Given an integer array nums, move all the even integers at the beginning of the array followed by all the odd integers.
# Return any array that satisfies this condition.

class Solution:
    def sortArrayByParity(self, nums):
        left = 0                 # pointer for even placement
        for i in range(len(nums)):
            if nums[i] % 2 == 0:  # if number is even
                nums[left], nums[i] = nums[i], nums[left]  # swap it to front
                left += 1          # move even pointer forward
        return nums


obj = Solution()
nums = [3, 1, 2, 4]
print(obj.sortArrayByParity(nums))  # Output: [2, 4, 3, 1]



'''
Step 1: i = 0 =>> nums[i] = 3
3 % 2 = 1 =>> Odd
So we do nothing.
Array stays [3, 1, 2, 4]
left = 0 (still)

Step 2: i = 1 =>> nums[i] = 1
1 % 2 = 1 =>> Odd
Do nothing.
Array stays [3, 1, 2, 4]
left = 0 (still)


Step 3: i = 2 =>> nums[i] = 2
2 % 2 = 0 =>> Even 
Swap nums[left] and nums[i] =>> swap index 0 and 2
Before swap: [3, 1, 2, 4]
After swap: [2, 1, 3, 4]
Move left forward =>> left = 1

Step 4: i = 3 =>> nums[i] = 4
4 % 2 = 0 =>> Even 
Swap nums[left] and nums[i] =>> swap index 1 and 3
Before swap: [2, 1, 3, 4]
After swap: [2, 4, 3, 1]
Move left forward =>> left = 2

'''

