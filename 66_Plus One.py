# You are given a large integer represented as an integer array digits, where each digits[i] is the ith digit of the integer. 
# The digits are ordered from most significant to least significant in left-to-right order. 
# The large integer does not contain any leading 0's.

# Increment the large integer by one and return the resulting array of digits.


class Solution:
    def plusOne(self, digits):
        i = len(digits) - 1 # i starts from the last index (rightmost digit).

        while i >= 0: # Loop until we process all digits.
            if digits[i] < 9: #If the current digit is less than 9 => Just add 1
                digits[i] += 1
                return digits # And return immediately because no carry is needed.
            digits[i] = 0
            i -= 1 # If digit is 9 => It becomes 0 and carry goes to left digit.

        return [1] + digits # If all digits were 9 (like 999) → after loop we add a new 1 at front.
    



obj = Solution()

print(obj.plusOne([1,2,3]))     # Output: [1, 2, 4]
print(obj.plusOne([4,3,2,1]))   # Output: [4, 3, 2, 2]
print(obj.plusOne([9,9,9]))     # Output: [1, 0, 0, 0]


