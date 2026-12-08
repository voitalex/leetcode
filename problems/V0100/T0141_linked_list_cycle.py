""" 0141. Linked List Cycle

Given head, the head of a linked list, determine if the linked list has a cycle in it.

There is a cycle in a linked list if there is some node in the list that can be reached again by
continuously following the next pointer. Internally, pos is used to denote the index of the node
that tail's next pointer is connected to. Note that pos is not passed as a parameter.

Return true if there is a cycle in the linked list. Otherwise, return false.

Example 1:
    Input: head = [3,2,0,-4], pos = 1
    Output: true
    Explanation: There is a cycle in the linked list, where the tail connects to the 1st node (0-indexed).

Example 2:
    Input: head = [1,2], pos = 0
    Output: true
    Explanation: There is a cycle in the linked list, where the tail connects to the 0th node.

Example 3:
    Input: head = [1], pos = -1
    Output: false
    Explanation: There is no cycle in the linked list.

Constraints:
  * The number of the nodes in the list is in the range [0, 10^4].
  * -10^5 <= Node.val <= 10^5
  * pos is -1 or a valid index in the linked-list.

Follow up: Can you solve it using O(1) (i.e. constant) memory?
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
    """ Linked List Cycle """

    def hasCycle(self, head: Optional[ListNode]) -> bool:
        """ Решение задачи """

        fast_iter = slow_iter = head
        while fast_iter is not None and fast_iter.next is not None:

            slow_iter = slow_iter.next
            fast_iter = fast_iter.next.next

            if slow_iter is fast_iter:
                return True

        return False


def test_solution():
    """ Тестирование задачи """

    solution = Solution()

    # Пример 1: head = [3,2,0,-4], pos = 1
    node_4 = ListNode(-4)
    node_2 = ListNode(2, ListNode(0, node_4))
    node_4.next = node_2
    head = ListNode(3, node_2)
    assert solution.hasCycle(head) is True

    # Пример 2: head = [1,2], pos = 0
    node_2 = ListNode(2)
    head = ListNode(1, node_2)
    node_2.next = head
    assert solution.hasCycle(head) is True

    # Пример 3: цикла нет
    assert solution.hasCycle(ListNode(1)) is False


if __name__ == '__main__':
    test_solution()
