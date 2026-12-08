""" 0101. Symmetric Tree

Given the root of a binary tree, check whether it is a mirror of itself
(i.e., symmetric around its center).

Example 1:

    Input: root = [1,2,2,3,4,4,3]
    Output: true

              1
           /    \
         2       2
       /  \    /  \
     3    4   4   3

Example 2:

    Input: root = [1,2,2,null,3,null,3]
    Output: false

            1
         /    \
       2       2
        \       \
         3       3

Constraints:
  * The number of nodes in the tree is in the range [1, 1000].
  * -100 <= Node.val <= 100
"""

from typing import Optional


class TreeNode:
    """ Узел дерева """

    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    """ Symmetric Tree """

    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        """ Решение задачи """

        def is_mirror(first: Optional[TreeNode], second: Optional[TreeNode]) -> bool:
            """ Проверяет, являются ли два дерева зеркальным отражением друг друга """

            if first is None and second is None:
                return True

            if first is not None and second is not None:
                return first.val == second.val \
                    and is_mirror(first.left, second.right) \
                    and is_mirror(first.right, second.left)

            return False

        return is_mirror(root, root)


def test_solution():
    """ Тестирование задачи """

    solution = Solution()

    assert solution.isSymmetric(
        TreeNode(1, TreeNode(2, TreeNode(3), TreeNode(4)), TreeNode(2, TreeNode(4), TreeNode(3)))) is True

    assert solution.isSymmetric(TreeNode(1, TreeNode(2, None, TreeNode(3)), TreeNode(2, None, TreeNode(3)))) is False


if __name__ == '__main__':
    test_solution()
