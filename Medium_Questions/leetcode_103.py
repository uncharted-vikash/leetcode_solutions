'''Given the root of a binary tree, return the zigzag level order traversal of its nodes' values. (i.e., from left to right, then right to left for the next level and alternate between).

 

Example 1:


Input: root = [3,9,20,null,null,15,7]
Output: [[3],[20,9],[15,7]]
Example 2:

Input: root = [1]
Output: [[1]]
Example 3:

Input: root = []
Output: []
 

Constraints:

The number of nodes in the tree is in the range [0, 2000].
-100 <= Node.val <= 100'''



# CODE: SOLUTION

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
from collections import deque
class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if not root: return []  # O(1)
        zig_zag = []    # O(1)

        q = deque([root])   # O(1)
        level = 0   # O(1)
        while q:    # O(N)
            level += 1  # O(1)
            result = [] # O(1)

            level_size = len(q) # O(N)
            for _ in range(level_size): # O(N)
                node = q.popleft()  # O(1)
                result.append(node.val) # O(1)

                if node.left: q.append(node.left)   # O(1)
                if node.right: q.append(node.right) # O(1)
            
            if level % 2 == 0:
                result.reverse()

            zig_zag.append(result)   

        return zig_zag
# Time : O(N)
# Space : O(N)

