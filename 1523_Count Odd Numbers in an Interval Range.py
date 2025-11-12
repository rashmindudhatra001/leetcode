# Given two non-negative integers low and high. Return the count of odd numbers between low and high (inclusive).

class Solution(object):
    def countOdds(self, low, high):
        return ((high - low) // 2) + (1 if (low % 2 != 0 or high % 2 != 0) else 0)
obj = Solution()
print(obj.countOdds(3, 7))   # Output: 3
print(obj.countOdds(8, 10))  # Output: 1


'''
low = 3, high = 7
(high - low) // 2 = (7 - 3) // 2 = 2
(low % 2 != 0 or high % 2 != 0) → True  (low=3 odd)
=> 2 + 1 = 3
 Output = 3
 
 
 
 low = 8, high = 10
(high - low) // 2 = (10 - 8) // 2 = 1
(low % 2 != 0 or high % 2 != 0) → False (both even)
=> 1 + 0 = 1
 Output = 1


'''