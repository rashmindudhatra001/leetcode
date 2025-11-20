# Given an integer columnNumber, return its corresponding column title as it appears in an Excel sheet.




class Solution:
    def convertToTitle(self, columnNumber):
        result = ""

        while columnNumber > 0:
            columnNumber -= 1
            result = chr((columnNumber % 26) + ord('A')) + result
            columnNumber //= 26

        return result

obj = Solution()
print(obj.convertToTitle(28))  # Output: AB
