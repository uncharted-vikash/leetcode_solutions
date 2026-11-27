/**
    Given a binary array nums, return the maximum length of a contiguous subarray with an equal number of 0 and 1.

 

Example 1:

Input: nums = [0,1]
Output: 2
Explanation: [0, 1] is the longest contiguous subarray with an equal number of 0 and 1.
Example 2:

Input: nums = [0,1,0]
Output: 2
Explanation: [0, 1] (or [1, 0]) is a longest contiguous subarray with equal number of 0 and 1.
Example 3:

Input: nums = [0,1,1,1,1,1,0,0,0]
Output: 6
Explanation: [1,1,1,0,0,0] is the longest contiguous subarray with equal number of 0 and 1.
 

Constraints:

1 <= nums.length <= 105
nums[i] is either 0 or 1.
 */

// CODE:SOLUTIONS

function findMaxLength(nums: number[]): number {
    let prefixSum = 0;
    let maxLength = 0;
    let mp = new Map<number, number>();
    mp.set(0, -1)

    for (let i = 0; i < nums.length; i++) {
        prefixSum += nums[i] === 0 ? -1 : 1;

        if (mp.has(prefixSum)) {
            maxLength = Math.max(maxLength, (i - mp.get(prefixSum)!));
        }else{
            mp.set(prefixSum, i);
        }

    }

    return maxLength;
};

// Time : O(N)
// Space : O(N)
// In map store prefixSum and it's index.
