# Balanced strings are those that have an equal quantity of 'L' and 'R' characters.

# Given a balanced string s, split it into some number of substrings such that:

# Each substring is balanced.
# Return the maximum number of balanced strings you can obtain.









class Solution:
    def balancedStringSplit(self, s):
        count = 0
        balance = 0

        for char in s:
            if char == 'L':
                balance += 1
            else:
                balance -= 1

            if balance == 0:
                count += 1

        return count

# Create object
obj = Solution()

# Call the function
s = "RLRRLLRLRL"
answer = obj.balancedStringSplit(s)

# Print answer
print(answer)
