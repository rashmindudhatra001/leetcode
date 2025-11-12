# Given an integer n, return true if it is a power of four. Otherwise, return false.
# An integer n is a power of four, if there exists an integer x such that n == 4x.

import math


class Solution:
    def isPowerOfFour(self, n):
        if n <= 0:
            return False  # negative or zero cannot be power of 4

        while n % 4 == 0:  # keep dividing by 4
            n //= 4

        return n == 1  # if end result is 1, it's a power of 4


class Solution1:
    def isPowerOfFour(self, n):
        if n <= 0:
            return False
        log_val = math.log(n, 4)
        return log_val.is_integer()


obj = Solution()
print(obj.isPowerOfFour(16))
print(obj.isPowerOfFour(123))

obj = Solution1()
print(obj.isPowerOfFour(16))
print(obj.isPowerOfFour(123))
