# Given an array nums of n integers where nums[i] is in the range [1, n], return an array of all the integers in the range [1, n] that do not appear in nums.



class Solution:
    def findDisappearedNumbers(self, nums):
        for num in nums:
            index = abs(num) - 1  # convert value to index
            if nums[index] > 0:
                nums[index] = -nums[index]  # mark visited number as negative

        result = []
        for i in range(len(nums)):
            if nums[i] > 0:  # positive index = number missing
                result.append(i + 1)
        return result


obj = Solution()
nums = [4,3,2,7,8,2,3,1]
print(obj.findDisappearedNumbers(nums))  # Output: [5, 6]
