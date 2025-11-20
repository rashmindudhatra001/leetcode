# There is a programming language with only four operations and one variable X:

# ++X and X++ increments the value of the variable X by 1.
# --X and X-- decrements the value of the variable X by 1.
# Initially, the value of X is 0.

# Given an array of strings operations containing a list of operations, return the final value of X after performing all the operations.

 
 
class Solution:
    def finalValueAfterOperations(self, operations):
        X = 0
        for op in operations:
            if op == "++X" or op == "X++":
                X += 1
            else:
                X -= 1
        return X

obj = Solution()

print(obj.finalValueAfterOperations(["--X","X++","X++"]))  # Output: 1
print(obj.finalValueAfterOperations(["++X","++X","X++"]))  # Output: 3
print(obj.finalValueAfterOperations(["X--","--X","X++"]))  # Output: -1





'''
Input:

["--X","X++","X++"]
Step-by-step:

--X → X = -1

X++ → X = 0

X++ → X = 1

Final Answer: 1






Input:

["++X","++X","X++"]

Steps:

++X → X = 1

++X → X = 2

X++ → X = 3

Final Answer: 3










Input:

["X--","--X","X++"]

Steps:

X-- → X = -1

--X → X = -2

X++ → X = -1

Final Answer: -1

'''



















'''













'''