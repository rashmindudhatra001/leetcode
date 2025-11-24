# Write an algorithm to determine if a number n is happy.

# A happy number is a number defined by the following process:

# Starting with any positive integer, replace the number by the sum of the squares of its digits.
# Repeat the process until the number equals 1 (where it will stay), or it loops endlessly in a cycle which does not include 1.
# Those numbers for which this process ends in 1 are happy.
# Return true if n is a happy number, and false if not.

class Solution:
    def isHappy(self, n):
        seen = set()

        while n != 1:
            if n in seen:
                return False
            seen.add(n)

            new_num = 0
            while n > 0:
                digit = n % 10
                new_num += digit * digit
                n //= 10

            n = new_num

        return True



obj = Solution()
print(obj.isHappy(19))   # True
print(obj.isHappy(2))    # False
