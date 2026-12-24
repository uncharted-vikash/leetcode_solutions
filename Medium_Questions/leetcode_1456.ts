/**
 * Given a string s and an integer k, return the maximum number of vowel letters in any substring of s with length k.

Vowel letters in English are 'a', 'e', 'i', 'o', and 'u'.

 

Example 1:

Input: s = "abciiidef", k = 3
Output: 3
Explanation: The substring "iii" contains 3 vowel letters.
Example 2:

Input: s = "aeiou", k = 2
Output: 2
Explanation: Any substring of length 2 contains 2 vowels.
Example 3:

Input: s = "leetcode", k = 3
Output: 2
Explanation: "lee", "eet" and "ode" contain 2 vowels.
 

Constraints:

1 <= s.length <= 105
s consists of lowercase English letters.
1 <= k <= s.length
 */


// code: solution

function maxVowels(s: string, k: number): number {
    const vowels = new Set(['a', 'e', 'i', 'o', 'u'])
    let left = 0;
    let right = 0;
    let countVowels = 0;
    let result = 0;

    while (right < s.length) {
        if (vowels.has(s[right])) {
            countVowels++;
        }

        if ((right - left + 1) === k) {
            result = Math.max(result, countVowels);

            // optimization early exit
            if (result === k) return k;

            if (vowels.has(s[left])) countVowels--;
            left++;
        }
        right++;
    }

    return result
};

/**
 * Time : O(N)
 * Space : O(1)
 */

