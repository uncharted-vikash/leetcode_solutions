'''You are climbing a staircase. It takes n steps to reach the top.

Each time you can either climb 1 or 2 steps. In how many distinct ways can you climb to the top?

 

Example 1:

Input: n = 2
Output: 2
Explanation: There are two ways to climb to the top.
1. 1 step + 1 step
2. 2 steps
Example 2:

Input: n = 3
Output: 3
Explanation: There are three ways to climb to the top.
1. 1 step + 1 step + 1 step
2. 1 step + 2 steps
3. 2 steps + 1 step
 

Constraints:

1 <= n <= 45'''


# code: solution

'''class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n

        dp_array = [0] * (n + 1)
        dp_array[1] = 1
        dp_array[2] = 2

        for i in range(3, n+1):
            dp_array[i] = dp_array[i-1] + dp_array[i-2]

        return dp_array[n]'''

# <>-----------------------------------------------------------------------<>

class Solution:
    def climbStairs_dp(self, n: int, dp_array: list[int]):
        if n <= 2:
            return n

        if dp_array[n] != -1:
            return dp_array[n]
        
        dp_array[n] = self.climbStairs_dp(n-1, dp_array) + self.climbStairs_dp(n-2, dp_array)

        return dp_array[n]

    def climbStairs(self, n: int) -> int:
        dp_array = [-1] * (n + 1)
        return self.climbStairs_dp(n, dp_array)
