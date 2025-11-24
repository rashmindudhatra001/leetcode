# Given a string columnTitle that represents the column title as appears in an Excel sheet, return its corresponding column number.

class Solution:
    def titleToNumber(self, columnTitle):
        result = 0
        
        for ch in columnTitle:
            result = result * 26 + (ord(ch) - ord('A') + 1)
        
        return result


obj = Solution()
print(obj.titleToNumber("A"))     # 1
print(obj.titleToNumber("Z"))     # 26
print(obj.titleToNumber("AA"))    # 27
print(obj.titleToNumber("AB"))    # 28
print(obj.titleToNumber("ZY"))    # 701
