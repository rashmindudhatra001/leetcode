# Roman numerals are represented by seven different symbols: I, V, X, L, C, D and M.

# Symbol       Value
# I             1
# V             5
# X             10
# L             50
# C             100
# D             500
# M             1000
# For example, 2 is written as II in Roman numeral, just two ones added together. 12 is written as XII, which is simply X + II. The number 27 is written as XXVII, which is XX + V + II.

# Roman numerals are usually written largest to smallest from left to right. However, the numeral for four is not IIII. Instead, the number four is written as IV. Because the one is before the five we subtract it making four. The same principle applies to the number nine, which is written as IX. There are six instances where subtraction is used:

# I can be placed before V (5) and X (10) to make 4 and 9. 
# X can be placed before L (50) and C (100) to make 40 and 90. 
# C can be placed before D (500) and M (1000) to make 400 and 900.
# Given a roman numeral, convert it to an integer.








class Solution:
    def romanToInt(self, s):
        # Mapping of Roman numerals to integer values
        roman_map = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M': 1000
        }

        total = 0  # This will store the final result
        prev_value = 0  # To keep track of the previous numeral's value

        # Loop through each Roman symbol from right to left
        for char in reversed(s):
            value = roman_map[char]

            # If current value is less than previous, subtract it
            if value < prev_value:
                total -= value
            else:
                total += value

            prev_value = value  # Update previous value

        return total


obj = Solution()
print(obj.romanToInt("III"))      # Output: 3
print(obj.romanToInt("LVIII"))    # Output: 58  (50 + 5 + 3)
print(obj.romanToInt("MCMXCIV"))  # Output: 1994








'''
III = 3 =>> (1 + 1 + 1)

LVIII = 58 =>> (50 + 5 + 1 + 1 + 1)

MCMXCIV = 1994 =>> (1000 + 900 + 90 + 4)
'''




