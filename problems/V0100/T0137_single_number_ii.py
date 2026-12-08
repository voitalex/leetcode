""" 0137. Single Number II

Given an integer array nums where every element appears three times except for one,
which appears exactly once. Find the single element and return it.

You must implement a solution with a linear runtime complexity and use only constant extra space.

Example 1:
    Input: nums = [2,2,3,2]
    Output: 3

Example 2:
    Input: nums = [0,1,0,1,0,1,99]
    Output: 99

Constraints:
  * 1 <= nums.length <= 3 * 10^4
  * -2^31 <= nums[i] <= 2^31 - 1
  * Each element in nums appears exactly three times except for one element which appears once.
"""

from typing import List


class Solution:
    """ Single Number II """

    def singleNumber(self, nums: List[int]) -> int:
        """ Решение задачи """

        nums.sort()

        index = 1
        while (index < len(nums)) and nums[index] == nums[index - 1]:
            index += 3

        return nums[index - 1]


def test_solution():
    """ Тестирование задачи """

    solution = Solution()

    assert solution.singleNumber([2, 2, 3, 2]) == 3
    assert solution.singleNumber([0, 1, 0, 1, 0, 1, 99]) == 99


if __name__ == '__main__':
    test_solution()
