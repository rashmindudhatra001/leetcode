# You are given an m x n integer grid accounts where accounts[i][j] is the amount of money the i​​​​​​​​​​​th​​​​ customer has in the j​​​​​​​​​​​th​​​​ bank. Return the wealth that the richest customer has.

# A customer's wealth is the amount of money they have in all their bank accounts. The richest customer is the customer that has the maximum wealth.








class Solution:
    def maximumWealth(self, accounts):
        max_wealth = 0 # This variable will store the maximum wealth found so far.

        for customer in accounts: # accounts is a list of lists.
            wealth = sum(customer) # Add all account balances of the current customer.
            if wealth > max_wealth: #If the current customer's wealth is higher than max_wealth => Update max_wealth.
                max_wealth = wealth

        return max_wealth #. => This is the final answer.



obj = Solution()

# Test inputs
print(obj.maximumWealth([[1,2,3],[3,2,1]]))  # Output: 6
print(obj.maximumWealth([[1,5],[7,3],[3,5]]))  # Output: 10
print(obj.maximumWealth([[2,8,7],[7,1,3],[1,9,5]]))  # Output: 17