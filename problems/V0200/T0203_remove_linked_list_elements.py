""" 0203. Remove Linked List Elements

Given the head of a linked list and an integer val, remove all the nodes of the linked list
that has Node.val == val, and return the new head.

Example 1:
    Input: head = [1,2,6,3,4,5,6], val = 6
    Output: [1,2,3,4,5]

Example 2:
    Input: head = [], val = 1
    Output: []

Example 3:
    Input: head = [7,7,7,7], val = 7
    Output: []


Constraints:
  * The number of nodes in the list is in the range [0, 104].
  * 1 <= Node.val <= 50
  * 0 <= val <= 50
"""

from typing import Optional


class ListNode:
    """ Элемент списка """

    def __init__(self, val: int = 0, next: Optional['ListNode'] = None):
        self.val: int = val
        self.next = next

    def __str__(self) -> str:
        return str(self.val)


class Solution:
    """ Remove Linked List Elements """

    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:
        """ Решение задачи """

        iter = ListNode(0, head)
        result = iter

        while iter.next:

            if iter.next.val == val:
                iter.next = iter.next.next
            else:
                iter = iter.next

        return result.next


def test_solution():
    """ Тестирование задачи """

    solution = Solution()

    result = solution.removeElements(
        ListNode(1, ListNode(2, ListNode(6, ListNode(3, ListNode(4, ListNode(5, ListNode(6))))))), 6
    )
    values = []
    node = result
    while node:
        values.append(node.val)
        node = node.next
    assert values == [1, 2, 3, 4, 5]

    assert solution.removeElements(None, 1) is None

    result = solution.removeElements(ListNode(7, ListNode(7, ListNode(7, ListNode(7)))), 7)
    values = []
    node = result
    while node:
        values.append(node.val)
        node = node.next
    assert values == []


if __name__ == '__main__':
    test_solution()
