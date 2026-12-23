'''Given two strings s and t, return true if they are equal when both are typed into empty text editors. '#' means a backspace character.

Note that after backspacing an empty text, the text will continue empty.

 

Example 1:

Input: s = "ab#c", t = "ad#c"
Output: true
Explanation: Both s and t become "ac".
Example 2:

Input: s = "ab##", t = "c#d#"
Output: true
Explanation: Both s and t become "".
Example 3:

Input: s = "a#c", t = "b"
Output: false
Explanation: s becomes "c" while t becomes "b".
 

Constraints:

1 <= s.length, t.length <= 200
s and t only contain lowercase letters and '#' characters.
 

Follow up: Can you solve it in O(n) time and O(1) space?'''

# code: solution

class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        n = len(s)
        m = len(t)

        i, j = (n-1), (m-1)

        skip_s = 0
        skip_t = 0

        while i >= 0 or j >= 0:

            while i >= 0:
                if s[i] == '#':
                    skip_s += 1
                    i -= 1
                    
                elif skip_s > 0:
                    i -= 1
                    skip_s -= 1
                    
                else:
                    break

            while j >= 0:
                if t[j] == '#':
                    skip_t += 1
                    j -= 1

                elif skip_t > 0:
                    j -= 1
                    skip_t -= 1

                else:
                    break

            first = s[i] if i >= 0 else '$'
            second = t[j] if j >= 0 else '$'

            if first != second:
                return False

            i -= 1
            j -= 1

        return True


# Time : O(N)
# Space : O(1)





        '''def build(text: str) -> str:
            stack: list[str] = []

            for ch in text:
                if ch == '#':
                    if stack:
                        stack.pop()

                else:
                    stack.append(ch)

            return "".join(stack)

        return build(s) == build(t)'''
        
