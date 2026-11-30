/**
 * Given an integer array nums, return an array answer such that answer[i] is equal to the product of all the elements of nums except nums[i].

The product of any prefix or suffix of nums is guaranteed to fit in a 32-bit integer.

You must write an algorithm that runs in O(n) time and without using the division operation.

 

Example 1:

Input: nums = [1,2,3,4]
Output: [24,12,8,6]
Example 2:

Input: nums = [-1,1,0,-3,3]
Output: [0,0,9,0,0]
 

Constraints:

2 <= nums.length <= 105
-30 <= nums[i] <= 30
The input is generated such that answer[i] is guaranteed to fit in a 32-bit integer.
 */


// <-------------=================================-------------------->

// CODE : SOLUTION

function productExceptSelf(nums: number[]): number[] {
    const n: number = nums.length;
    const result: number[] = new Array<number>(n).fill(0);

    result[0] = 1;

    for (let i = 1; i < n; i++) {
        result[i] = result[i-1] * nums[i-1];
    }

    let suffix: number = 1;

    for (let i = n-1; i > -1; i--) {
        result[i] = suffix * result[i];
        suffix *= nums[i];
    }

    return result;
};

/**
Time : O(N)
Space : O(N)
 */

