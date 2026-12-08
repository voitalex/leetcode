""" 0136. Single Number

Given a non-empty array of integers nums, every element appears twice except for one. Find that single one.

You must implement a solution with a linear runtime complexity and use only constant extra space.

Example 1:
    Input: nums = [2,2,1]
    Output: 1

Example 2:
    Input: nums = [4,1,2,1,2]
    Output: 4

Example 3:
    Input: nums = [1]
    Output: 1

Constraints:
  * 1 <= nums.length <= 3 * 104
  * -3 * 104 <= nums[i] <= 3 * 104
  * Each element in the array appears twice except for one element which appears only once.
"""

import operator
from functools import reduce
from typing import List


class Solution:
    """ Single Number """

    def singleNumber(self, nums: List[int]) -> int:
        """ Решение задачи """
        return reduce(operator.xor, nums, 0)


def test_solution():
    """ Тестирование задачи """

    solution = Solution()

    assert solution.singleNumber([2, 2, 1]) == 1
    assert solution.singleNumber([4, 1, 2, 1, 2]) == 4
    assert solution.singleNumber([1]) == 1


if __name__ == '__main__':
    test_solution()
