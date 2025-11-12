# Given an integer n, return a string array answer (1-indexed) where:

# answer[i] == "FizzBuzz" if i is divisible by 3 and 5.
# answer[i] == "Fizz" if i is divisible by 3.
# answer[i] == "Buzz" if i is divisible by 5.
# answer[i] == i (as a string) if none of the above conditions are true.


class Solution:
    def fizzBuzz(self, n):
        result = []  # List to store the output strings

        # Loop from 1 to n (inclusive)
        for i in range(1, n + 1):
            # Check divisibility conditions
            if i % 3 == 0 and i % 5 == 0:
                result.append("FizzBuzz")  # Divisible by both 3 and 5
            elif i % 3 == 0:
                result.append("Fizz")      # Divisible by 3 only
            elif i % 5 == 0:
                result.append("Buzz")      # Divisible by 5 only
            else:
                result.append(str(i))      # Neither, so add number as string

        return result  # Return the final list

obj = Solution()
print(obj.fizzBuzz(5))
print(obj.fizzBuzz(15))


