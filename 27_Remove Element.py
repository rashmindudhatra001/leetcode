# Given an integer array nums and an integer val, remove all occurrences of val in nums in-place. The order of the elements may be changed. Then return the number of elements in nums which are not equal to val.

# Consider the number of elements in nums which are not equal to val be k, to get accepted, you need to do the following things:

# Change the array nums such that the first k elements of nums contain the elements which are not equal to val. The remaining elements of nums are not important as well as the size of nums.
# Return k.
# Custom Judge:

# The judge will test your solution with the following code:

# int[] nums = [...]; // Input array
# int val = ...; // Value to remove
# int[] expectedNums = [...]; // The expected answer with correct length.
#                             // It is sorted with no values equaling val.

# int k = removeElement(nums, val); // Calls your implementation

# assert k == expectedNums.length;
# sort(nums, 0, k); // Sort the first k elements of nums
# for (int i = 0; i < actualLength; i++) {
#     assert nums[i] == expectedNums[i];
# }
# If all assertions pass, then your solution will be accepted.





class Solution:
    def removeElement(self, nums, val):
        k = 0  # Pointer for the position of next non-val element
        
        for i in range(len(nums)):  # Loop through each element
            if nums[i] != val:  # If current number is NOT the value to remove
                nums[k] = nums[i]  # Move it to the 'front' (index k)
                k += 1  # Increase the counter for next non-val position
        
        return k  # k is the count of non-val number
    
    
    
    
    
obj = Solution()
nums = [3, 2, 2, 3]
val = 3
k = obj.removeElement(nums, val)
print(k)      # Output: 2
print(nums)   # Output: [2, 2, _, _]
    
    
    
    