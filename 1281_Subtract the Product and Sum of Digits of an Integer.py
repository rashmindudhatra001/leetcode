# Given an integer number n, return the difference between the product of its digits and the sum of its digits.


class Solution:
    def subtractProductAndSum(self, n):
        product = 1   
        total_sum = 0 

        for digit in str(n):       
            d = int(digit)         
            product *= d           
            total_sum += d        

        return product - total_sum 
 
        
        
        
obj = Solution()
print(obj.subtractProductAndSum(234))   # Output: 15
print(obj.subtractProductAndSum(4421))  # Output: 21

        
        
        
        
        
        
        
        
        
        
        
'''

Input: n = 234
Digits => 2, 3, 4

Product = 2 * 3 * 4 = 24  
Sum = 2 + 3 + 4 = 9  
Difference = 24 - 9 = 15

Output: 15




Input: n = 4421
Product = 4 * 4 * 2 * 1 = 32  
Sum = 4 + 4 + 2 + 1 = 11  
Difference = 32 - 11 = 21

Output: 21


'''        
