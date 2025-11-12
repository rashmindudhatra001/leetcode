# Given a string s consisting of words and spaces, return the length of the last word in the string.

# A word is a maximal substring consisting of non-space characters only.





class Solution:
    def lengthOfLastWord(self, s):
        s = s.strip()  
        words = s.split(" ")  
        return len(words[-1])  
    
    
class Solution1:
    def lengthOfLastWord(self, s):
        return len(s.split()[-1])
    
    
    
obj = Solution()
print(obj.lengthOfLastWord("Hello World"))             # Output: 5
print(obj.lengthOfLastWord("   fly me   to   the moon  "))  # Output: 4
print(obj.lengthOfLastWord("luffy is still joyboy"))   # Output: 6


obj = Solution1()
print(obj.lengthOfLastWord("Hello World"))             # Output: 5
print(obj.lengthOfLastWord("   fly me   to   the moon  "))  # Output: 4
print(obj.lengthOfLastWord("luffy is still joyboy"))   # Output: 6
    