/**
 * We define the usage of capitals in a word to be right when one of the following cases holds:

All letters in this word are capitals, like "USA".
All letters in this word are not capitals, like "leetcode".
Only the first letter in this word is capital, like "Google".
Given a string word, return true if the usage of capitals in it is right.

 

Example 1:

Input: word = "USA"
Output: true
Example 2:

Input: word = "FlaG"
Output: false
 

Constraints:

1 <= word.length <= 100
word consists of lowercase and uppercase English letters.
 */

// <===============TYPSCRIPT===========================-------------------->

// CODE: SOLUTION

function detectCapitalUse(word: string): boolean {
    const n = word.length;
    let capitalCount = 0;

    for (let ch of word) {
        if (ch === ch.toUpperCase()) {
            capitalCount++;
        }
    }
    if (capitalCount === n || capitalCount === 0  || (capitalCount === 1 && word[0] === word[0].toUpperCase())) {
            return true;
        }

    return false;
};

/**
Time: O(N)
Space : O(1) */



// <-----PYTHON----------------------------------------------------------->

/**
 * class Solution:
    def detectCapitalUse(self, word: str) -> bool:
        n = len(word)
        capital_count = 0

        for ch in word:
            if ch.isupper():
                capital_count += 1
            
        if capital_count == n or capital_count == 0 or (capital_count == 1 and word[0].isupper()) :
            return True

    
        return False

# Time: O(100) ~~  O(1)
# Space : O(1)
 */

