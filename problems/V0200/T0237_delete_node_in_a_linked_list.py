""" 0237. Delete Node in a Linked List

There is a singly-linked list "head" and we want to delete a node "node" in it.

You are given the node to be deleted node. You will not be given access to the first node of head.

All the values of the linked list are unique, and it is guaranteed
that the given node "node" is not the last node in the linked list.

Delete the given node. Note that by deleting the node, we do not mean removing it from memory. We mean:
  * The value of the given node should not exist in the linked list.
  * The number of nodes in the linked list should decrease by one.
  * All the values before node should be in the same order.
  * All the values after node should be in the same order.

Example 1:
    Input: head = [4,5,1,9], node = 5
    Output: [4,1,9]
    Explanation: You are given the second node with value 5, the linked list should become 4 -> 1 -> 9 after calling your function.

Example 2:
    Input: head = [4,5,1,9], node = 1
    Output: [4,5,9]
    Explanation: You are given the third node with value 1, the linked list should become 4 -> 5 -> 9 after calling your function.

Constraints:
  * The number of the nodes in the given list is in the range [2, 1000].
  * -1000 <= Node.val <= 1000
  * The value of each node in the list is unique.
  * The node to be deleted is in the list and is not a tail node.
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
    """ Delete Node in a Linked List """

    def deleteNode(self, node):
        """ Решение задачи """

        while True:

            node.val = node.next.val

            if node.next.next is None:
                node.next = None
                break

            node = node.next


def test_solution():
    """ Тестирование задачи """

    solution = Solution()

    node = ListNode(5, ListNode(1, ListNode(9)))
    head = ListNode(4, node)
    solution.deleteNode(node)
    values = []
    current = head
    while current:
        values.append(current.val)
        current = current.next
    assert values == [4, 1, 9]

    node = ListNode(1, ListNode(9))
    head = ListNode(4, ListNode(5, node))
    solution.deleteNode(node)
    values = []
    current = head
    while current:
        values.append(current.val)
        current = current.next
    assert values == [4, 5, 9]


if __name__ == '__main__':
    test_solution()
