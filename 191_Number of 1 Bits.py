# Given a positive integer n, write a function that returns the number of set bits in its binary representation (also known as the Hamming weight).

class Solution:
    def hammingWeight(self, n):
        count = 0
        while n > 0:
            if n & 1:      
                count += 1
            n = n >> 1        
        return count


class Solution1:
    def hammingWeight(self, n):
        return bin(n).count("1")


obj = Solution()
print(obj.hammingWeight(11))     # Output: 3
print(obj.hammingWeight(128))    # Output: 1
print(obj.hammingWeight(4294967293))  # Output: 31


obj = Solution1()
print(obj.hammingWeight(11))     # Output: 3
print(obj.hammingWeight(128))    # Output: 1
print(obj.hammingWeight(4294967293))  # Output: 31


'''

bin(11) → '0b1011'
'0b1011'.count('1') → 3


'''