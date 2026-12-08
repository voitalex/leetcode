""" 0002. Add Two Numbers

You are given two non-empty linked lists representing two non-negative integers. The digits are stored
in reverse order, and each of their nodes contains a single digit. Add the two numbers and return the sum as
a linked list.

You may assume the two numbers do not contain any leading zero, except the number 0 itself.

Example 1:
    Input: l1 = [2,4,3], l2 = [5,6,4]
    Output: [7,0,8]
    Explanation: 342 + 465 = 807

Example 2:
    Input: l1 = [0], l2 = [0]
    Output: [0]

Example 3:
    Input: l1 = [9,9,9,9,9,9,9], l2 = [9,9,9,9]
    Output: [8,9,9,9,0,0,0,1]

Constraints:
  * The number of nodes in each linked list is in the range [1, 100].
  * 0 <= Node.val <= 9

It is guaranteed that the list represents a number that does not have leading zeros.
"""

from dataclasses import dataclass
from typing import List, Optional



from dataclasses import dataclass
from typing import List, Optional


@dataclass(frozen=True)
class ListNode:
    """ Однонаправленный связанный список """
    value: int
    next: Optional['ListNode'] = None


class Solution:
    """ Add Two Numbers """

    @staticmethod
    def convert_linked_list_to_number(lst: ListNode) -> int:
        """ Возвращает целочисленное значение на основе значений связанного списка """

        digits: List[int] = []
        current: Optional[ListNode] = lst
        while current:
            digits.append(current.value)
            current = current.next
        return int(''.join(str(digit) for digit in digits[::-1]))

    @staticmethod
    def convert_number_to_linked_list(value: int) -> ListNode:
        """ Возвращает связанный список на основе целочисленного значения """

        digits = [int(ch) for ch in list(str(value))]
        result = ListNode(digits[0])
        for digit in digits[1:]:
            result = ListNode(digit, result)

        return result

    def addTwoNumbers(self, l1: ListNode, l2: ListNode) -> ListNode:
        """ Решение задачи """

        first, second = self.convert_linked_list_to_number(l1), self.convert_linked_list_to_number(l2)
        return self.convert_number_to_linked_list(first + second)


def test_solution():
    """ Тестирование задачи """

    solution = Solution()

    result = solution.addTwoNumbers(ListNode(2, ListNode(4, ListNode(3))), ListNode(5, ListNode(6, ListNode(4))))
    values = []
    node = result
    while node:
        values.append(node.value)
        node = node.next
    assert values == [7, 0, 8]

    result = solution.addTwoNumbers(ListNode(0), ListNode(0))
    assert result.value == 0

    result = solution.addTwoNumbers(
        ListNode(9, ListNode(9, ListNode(9, ListNode(9, ListNode(9, ListNode(9, ListNode(9))))))),
        ListNode(9, ListNode(9, ListNode(9, ListNode(9))))
    )
    values = []
    node = result
    while node:
        values.append(node.value)
        node = node.next
    assert values == [8, 9, 9, 9, 0, 0, 0, 1]


if __name__ == '__main__':
    test_solution()
