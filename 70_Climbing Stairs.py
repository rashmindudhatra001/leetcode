# You are climbing a staircase. It takes n steps to reach the top.

# Each time you can either climb 1 or 2 steps. In how many distinct ways can you climb to the top?




class Solution:
    def climbStairs(self, n):
        if n <= 2:
            return n

        a, b = 1, 2   # ways for step 1 and step 2
        for _ in range(3, n + 1):
            a, b = b, a + b   # Fibonacci pattern

        return b


obj = Solution()
print(obj.climbStairs(2))  # Output: 2
print(obj.climbStairs(3))  # Output: 3
print(obj.climbStairs(5))  # Output: 8
