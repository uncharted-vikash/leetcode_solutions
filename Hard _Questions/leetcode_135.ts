/**
 * There are n children standing in a line.

Each child is assigned a rating value given in the integer array ratings.

You are giving candies to these children subjected to the following requirements:

Each child must have at least one candy.
Children with a higher rating get more candies than their neighbors.
Return the minimum number of candies you need to have to distribute the candies to the children.

 

Example 1:

Input: ratings = [1,0,2]
Output: 5
Explanation: You can allocate to the first, second and third child with 2, 1, 2 candies respectively.
Example 2:

Input: ratings = [1,2,2]
Output: 4
Explanation: You can allocate to the first, second and third child with 1, 2, 1 candies respectively.
The third child gets 1 candy because it satisfies the above two conditions.
 

Constraints:

1 <= n == ratings.length <= 5 * 104
0 <= ratings[i] <= 5 * 104
 */



// code: solutions

function candy(ratings: number[]): number {
    const n = ratings.length;

    const leftNeighbor: number[] = new Array(n).fill(1);
    const rightNeighbor: number[] = new Array(n).fill(1);

    // left neighbor
    for (let i = 0; i < n; i++) {
        if (i > 0 && ratings[i] > ratings[i-1]) {
            leftNeighbor[i] += leftNeighbor[i-1]
        }
    }

    // right neighbor
    for (let j = n-2; j > -1; j--) {
        if (ratings[j] > ratings[j+1]) {
            rightNeighbor[j] += rightNeighbor[j+1]
        }
    }

    let totalCandy = 0;

    for (let k = 0; k < n; k++) {
        totalCandy += Math.max(leftNeighbor[k], rightNeighbor[k])
    }

    return totalCandy;
};


// class Solution:
//     def candy(self, ratings: list[int]) -> int:
//         n = len(ratings)
//         left_neighbor = [1]*n
//         right_neighbor = [1]*n
 

//         # forward traverse
//         for i in range(n):
//             if i > 0 and ratings[i] > ratings[i-1]:
//                 left_neighbor[i] += left_neighbor[i-1]

//         # backward traverse
//         for j in range(n-2, -1, -1):
//             if ratings[j] > ratings[j+1]: 
//                 right_neighbor[j] += right_neighbor[j+1]
        
//         total_candy = 0

//         for k in range(n):
//             total_candy += max(left_neighbor[k] , right_neighbor[k])

//         return total_candy

// Time : O(3N)  ~~  O(N)
// Space : O(2N)


                