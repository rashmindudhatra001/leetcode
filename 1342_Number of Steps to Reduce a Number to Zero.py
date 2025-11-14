# Given an integer num, return the number of steps to reduce it to zero.

# In one step, if the current number is even, you have to divide it by 2, otherwise, you have to subtract 1 from it.

 




class Solution:
    def numberOfSteps(self, num):
        steps = 0

        while num > 0:
            if num % 2 == 0:      
                num = num // 2
            else:              
                num = num - 1

            steps += 1        

        return steps



obj = Solution()
print(obj.numberOfSteps(14))




'''
class Solution:
    def numberOfSteps(self, num):
        steps = 0

        while 14 > 0:
            if 14 % 2 == 0:      
                7 = 14 // 2
            else:              
                num = num - 1

            steps += 1        

        return steps =1
        
        
        
class Solution:
    def numberOfSteps(self, num):
        steps = 1

        while 7 > 0:
            if 7 % 2 == 0:      
            num = num // 2
            else:              
                6 = 7 - 1

            steps += 2      

        return steps = 2      
        
        
class Solution:
    def numberOfSteps(self, num):
        steps = 2

        while 6 > 0:
            if 6 % 2 == 0:      
            3 = 6 // 2
            else:              
                num = num - 1

            steps += 3      

        return steps = 3
        
        
        
class Solution:
    def numberOfSteps(self, num):
        steps = 3

        while 3 > 0:
            if 3 % 2 == 0:      
            num = num // 2
            else:              
                2 = 73 - 1

            steps += 4      

        return steps = 4
        
        
        
 class Solution:
    def numberOfSteps(self, num):
        steps = 4

        while 2 > 0:
            if 2 % 2 == 0:      
            num = num // 2
            else:              
                num = num - 1

            steps += 5     

        return steps = 5
        
        
        
class Solution:
    def numberOfSteps(self, num):
        steps = 5

        while 0 > 0:
            if num % 2 == 0:      
            num = num // 2
            else:              
                num = num - 1

            steps += 6     

        return steps = 6             

'''
