""" 0066. Plus One

Given a non-empty array of decimal digits representing a non-negative integer, increment one to the integer.

The digits are stored such that the most significant digit is at the head of the list, and each element
in the array contains a single digit.

You may assume the integer does not contain any leading zero, except the number 0 itself.

Example 1:
    Input: digits = [1,2,3]
    Output: [1,2,4]
    Explanation: The array represents the integer 123.

Example 2:
    Input: digits = [4,3,2,1]
    Output: [4,3,2,2]
    Explanation: The array represents the integer 4321.

Example 3:
    Input: digits = [0]
    Output: [1]

Constraints:
  * 1 <= digits.length <= 100
  * 0 <= digits[i] <= 9
"""

from typing import List


class Solution:
    """ Plus One """

    def plusOne(self, digits: List[int]) -> List[int]:
        """ Решение задачи """

        num: int = sum((10 ** index) * digit for index, digit in enumerate(digits[::-1]))
        return [int(i) for i in str(num + 1)]


def test_solution():
    """ Тестирование задачи """

    solution = Solution()

    assert solution.plusOne([1, 2, 3]) == [1, 2, 4]
    assert solution.plusOne([4, 3, 2, 1]) == [4, 3, 2, 2]
    assert solution.plusOne([0]) == [1]


if __name__ == '__main__':
    test_solution()
