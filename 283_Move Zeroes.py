# Given an integer array nums, move all 0's to the end of it while maintaining the relative order of the non-zero elements.
# Note that you must do this in-place without making a copy of the array.




class Solution(object):
    def moveZeroes(self, nums):
        lastNonZeroFoundAt = 0

        for i in range(len(nums)):
            if nums[i] != 0:
                nums[lastNonZeroFoundAt], nums[i] = nums[i], nums[lastNonZeroFoundAt]
                lastNonZeroFoundAt += 1



obj = Solution()
nums = [0, 1, 0, 3, 12]
obj.moveZeroes(nums)
print(nums)  # Output: [1, 3, 12, 0, 0]



