# You are given a non-negative floating point number rounded to two decimal places celsius, that denotes the temperature in Celsius.

# You should convert Celsius into Kelvin and Fahrenheit and return it as an array ans = [kelvin, fahrenheit].

# Return the array ans. Answers within 10-5 of the actual answer will be accepted.

# Note that:

# Kelvin = Celsius + 273.15
# Fahrenheit = Celsius * 1.80 + 32.00






class Solution:
    def convertTemperature(self, celsius): # Defines a class and a function that takes celsius as input.
        kelvin = celsius + 273.15 # Formula to convert Celsius = Kelvin:
        fahrenheit = celsius * 9/5 + 32 # Formula to convert Celsius = Fahrenheit:
        return [kelvin, fahrenheit] # Returns a list of both converted temperatures.


obj = Solution()

print(obj.convertTemperature(36.50))   # Example -> [309.65, 97.7]
print(obj.convertTemperature(0.00))     # Example -> [273.15, 32.0]
print(obj.convertTemperature(100.00))   # Example -> [373.15, 212.0]