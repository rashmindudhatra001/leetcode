# Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid.
# An input string is valid if:
# Open brackets must be closed by the same type of brackets.
# Open brackets must be closed in the correct order.
# Every close bracket has a corresponding open bracket of the same type.



class Solution:
    def isValid(self, s):
        stack = []  # To store opening brackets
        mapping = {')': '(', '}': '{', ']': '['}  # Map closing to opening

        for char in s:
            # If it's a closing bracket
            if char in mapping:
                # Pop top element from stack (if stack is not empty)
                top_element = stack.pop() if stack else '#'

                # Check if it matches the correct opening bracket
                if mapping[char] != top_element:
                    return False
            else:
                # If it's an opening bracket, push to stack
                stack.append(char)

        # In the end, stack should be empty if all brackets matched
        return not stack



obj = Solution()
print(obj.isValid("()"))        # True
print(obj.isValid("()[]{}"))    # True
print(obj.isValid("(]"))        # False
print(obj.isValid("([)]"))      # False
print(obj.isValid("{[]}"))      # True

'''
1.Input: s = "()"
Output: True
'(' opens and ')' closes properly


2.Input: s = "([)]"
Output: False
→ '(' and '[' open, but ')' tries to close '['  wrong order.


'''