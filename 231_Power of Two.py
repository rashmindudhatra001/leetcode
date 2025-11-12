# Given an integer n, return true if it is a power of two. Otherwise, return false.
# An integer n is a power of two, if there exists an integer x such that n == 2x.

class Solution:
    def isPowerOfTwo(self, n):
        # Power of two numbers are always positive
        if n <= 0:
            return False
        
        # Keep dividing n by 2 while it’s even
        while n % 2 == 0:
            n = n // 2
        
        # If the final result is 1, then it’s a power of two
        return n == 1

obj = Solution()
print(obj.isPowerOfTwo(1))   # True (2^0)
print(obj.isPowerOfTwo(16))  # True (2^4)
print(obj.isPowerOfTwo(3))   # False
print(obj.isPowerOfTwo(32))  # True (2^5)
print(obj.isPowerOfTwo(12))  # False


'''
Example: n = 16

 n = 16 → divisible by 2 → divide → n = 8
 n = 8 → divide → n = 4
 n = 4 → divide → n = 2
 n = 2 → divide → n = 1 
→ Since final result is 1 → True

Example: n = 12

 n = 12 → divide → n = 6
 n = 6 → divide → n = 3
 n = 3 → not divisible by 2 
→ Final n != 1 → False
'''