'''Given a string s, reverse only all the vowels in the string and return it.

The vowels are 'a', 'e', 'i', 'o', and 'u', and they can appear in both lower and upper cases, more than once.

 

Example 1:

Input: s = "IceCreAm"

Output: "AceCreIm"

Explanation:

The vowels in s are ['I', 'e', 'e', 'A']. On reversing the vowels, s becomes "AceCreIm".

Example 2:

Input: s = "leetcode"

Output: "leotcede"

 

Constraints:

1 <= s.length <= 3 * 105
s consist of printable ASCII characters.'''

# code: solution

class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = {'a', 'e', 'i', 'o', 'u', 'A', 'E','I', 'O', 'U'}
        res = ['']*len(s)   #  O(N)
        left, right = 0, len(s) - 1

        while left <= right: # O(N)
            if s[left] not in vowels: # O(1)
                res[left] = s[left]
                left += 1

            elif s[right] not in vowels: # O(1)
                res[right] = s[right]
                right -= 1

            else:
                res[left] = s[right]
                res[right] = s[left]

                left += 1
                right -= 1

        return  "".join(res)    # O(N)

# Time : O(N)
# space : O(N)

