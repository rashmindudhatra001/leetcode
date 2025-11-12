# Given an integer num, repeatedly add all its digits until the result has only one digit, and return it.

class Solution:
    def addDigits(self, num):
        # Keep looping until the number becomes a single digit
        while num >= 10:
            sum_digits = 0
            for digit in str(num):     # Convert number to string to iterate through digits
                sum_digits += int(digit)
            num = sum_digits           # Replace num with the sum of its digits
        return num                      # Return final single digit


obj = Solution()
print(obj.addDigits(38))   # Output: 2
print(obj.addDigits(0))    # Output: 0


'''
1. Input: num = 38
Step-by-step:

3 + 8 = 11

1 + 1 = 2
Output: 2

2. Input: num = 0
Output: 0

'''