# Reverse bits of a given 32 bits signed integer.

class Solution:
    def reverseBits(self, n):
        result = 0
        for i in range(32):
            bit = n & 1
            result = (result << 1) | bit
            n >>= 1
        return result

obj = Solution()
print(obj.reverseBits(43261596))  
# Output: 964176192
