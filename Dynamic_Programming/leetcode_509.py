'''The Fibonacci numbers, commonly denoted F(n) form a sequence, called the Fibonacci sequence, such that each number is the sum of the two preceding ones, starting from 0 and 1. That is,

F(0) = 0, F(1) = 1
F(n) = F(n - 1) + F(n - 2), for n > 1.
Given n, calculate F(n).

 

Example 1:

Input: n = 2
Output: 1
Explanation: F(2) = F(1) + F(0) = 1 + 0 = 1.
Example 2:

Input: n = 3
Output: 2
Explanation: F(3) = F(2) + F(1) = 1 + 1 = 2.
Example 3:

Input: n = 4
Output: 3
Explanation: F(4) = F(3) + F(2) = 2 + 1 = 3.
 

Constraints:

0 <= n <= 30'''


# method's :-

# using recursion :--
'''class Solution:
    def fib(self, n: int) -> int:
        if n == 0 or n == 1:
            return n

        return self.fib(n-1) + self.fib(n-2) '''

#<>--------------------------------------------------------------<>

# using dynamic programming :-- (dp + recursion)
'''class Solution:
    def fib_dp(self, n: int , res: list[int]) -> int:
        if n <= 1:
            return n
        
        if res[n] != -1:
            return res[n]

        res[n] = self.fib_dp(n-1, res) + self.fib_dp(n-2, res)
        return res[n]

    def fib(self, n: int) -> int:
        res = [-1] * (n+1)
        return  self.fib_dp(n, res) 
        
# Time : O(N)
# Space : O(N)'''

#<>--------------------------------------------------------------<>

# typescript + Iterative :--
'''function fib(n: number): number {
    if (n === 0 || n === 1) return n;

    let prev2 = 0
    let prev1 = 1

    for (let i = 2; i <= n; i++) {
        let curr = prev1 + prev2
        prev2 = prev1
        prev1 = curr
    }

    return prev1
};

/**
Time : O(N)
Space : O(1)
 */'''

#<>--------------------------------------------------------------<>

'''class Solution:
    def fib(self, n: int) -> int:
        if n == 0 or n == 1:
            return n

        dp_array = [0] * (n+1)
        dp_array[0] = 0
        dp_array[1] = 1

        for i in range(2, n+1):
            dp_array[i] = dp_array[i-1] + dp_array[i-2]

        return dp_array[n] 

# Time : O(N)
# Space O(N)   '''

