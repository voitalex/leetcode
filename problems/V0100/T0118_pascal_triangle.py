""" 0118. Pascal's Triangle

Given an integer numRows, return the first numRows of Pascal's triangle.

In Pascal's triangle, each number is the sum of the two numbers directly above it as shown:

             1
            1 1
           1 2 1
          1 3 3 1

Example 1:
    Input: numRows = 5
    Output: [[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]

Example 2:
    Input: numRows = 1
    Output: [[1]]

Constraints:
  * 1 <= numRows <= 30
"""

from typing import List


class Solution:
    """ Pascal's Triangle """

    def generate(self, numRows: int) -> List[List[int]]:
        """ Решение задачи """

        triangle: List[List[int]] = []

        for row in range(numRows):
            triangle.append([1] * (row + 1))

            for position in range(1, row):
                triangle[row][position] = triangle[row - 1][position - 1] + triangle[row - 1][position]

        return triangle


def test_solution():
    """ Тестирование задачи """

    solution = Solution()

    assert solution.generate(5) == [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
    assert solution.generate(1) == [[1]]


if __name__ == '__main__':
    test_solution()
