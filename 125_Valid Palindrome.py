# A phrase is a palindrome if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, it reads the same forward and backward. Alphanumeric characters include letters and numbers.

# Given a string s, return true if it is a palindrome, or false otherwise.



class Solution:
    def isPalindrome(self, s):
        clean = ""

        # keep only alphanumeric + lowercase
        for ch in s:
            if ch.isalnum():
                clean += ch.lower()

        # check palindrome
        return clean == clean[::-1]



obj = Solution()
print(obj.isPalindrome("A man, a plan, a canal: Panama"))   # True
print(obj.isPalindrome("race a car"))                       # False
print(obj.isPalindrome("   "))                              # True
