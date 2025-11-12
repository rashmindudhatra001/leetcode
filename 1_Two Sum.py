# Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.

# You may assume that each input would have exactly one solution, and you may not use the same element twice.

# You can return the answer in any order.1. Two Sum


class Solution:
    def twoSum(self, nums, target):
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]


# Create object
obj = Solution()

# Call the function with inputs
result = obj.twoSum([2, 7, 11, 15], 9)
result1 = obj.twoSum([3, 2, 4], 6)
result2 = obj.twoSum([3, 3], 6)

# Print the output
print(result, result1, result2)


'''
1. result = obj.twoSum([2, 7, 11, 15], 9)

nums = 2, 7, 11, 15
target = 9
len(nums) = 4

Loop trace:

i = 0 (nums[i] = 2)
inner: j = 1 => nums[j] = 7
sum = nums[0] + nums[1] = 2 + 7 = 9
check 9 == target(9) => True
action: return 0, 1
Final output for call 1: [0, 1]



2. result1 = obj.twoSum([3, 2, 4], 6)



nums = [3, 2, 4]
target = 6
len(nums) = 3

Loop trace:
i = 0 (nums[i] = 3)
j = 1 => nums[j] = 2
sum = 3 + 2 = 5 => 5 == 6? no
j = 2 => nums[j] = 4
sum = 3 + 4 = 7 => 7 == 6? no
i = 1 (nums[i] = 2)
j = 2 => nums[j] = 4
sum = 2 + 4 = 6 => 6 == 6? yes
action: return [1, 2] 
final output for call 2: [1, 2]




nums = [3, 3]
target = 6
len(nums) = 2

Loop trace:
i = 0 (nums[i] = 3)
j = 1 → nums[j] = 3
sum = 3 + 3 = 6 → 6 == 6? Yes
action: return [0, 1] 
Final output for call 3: [0, 1]


'''
