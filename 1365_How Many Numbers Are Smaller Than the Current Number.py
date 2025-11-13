# Given the array nums, for each nums[i] find out how many numbers in the array are smaller than it. 
# That is, for each nums[i] you have to count the number of valid j's such that j != i and nums[j] < nums[i].

# Return the answer in an array.




class Solution:
    def smallerNumbersThanCurrent(self, nums):
        result = []
        for i in nums:
            count = 0
            for j in nums:
                if j < i:
                    count += 1
            result.append(count)
        return result


obj = Solution()
print(obj.smallerNumbersThanCurrent([8,1,2,2,3]))  # [4,0,1,1,3]
print(obj.smallerNumbersThanCurrent([6,5,4,8]))    # [2,1,0,3]
print(obj.smallerNumbersThanCurrent([7,7,7,7]))    # [0,0,0,0]



