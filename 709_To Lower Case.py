#Given a string s, return the string after replacing every uppercase letter with the same lowercase letter.

class Solution(object):
    def toLowerCase(self, s):
        # convert the input string to lowercase
        return s.lower()
    
obj = Solution()
print(obj.toLowerCase("HELLO"))     # Output: "hello"
print(obj.toLowerCase("Python123")) # Output: "python123"