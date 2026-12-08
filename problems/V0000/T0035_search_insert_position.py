""" 0035. Search Insert Position

Given a sorted array of distinct integers and a target value, return the index if the target is found.
If not, return the index where it would be if it were inserted in order.

You must write an algorithm with O(log n) runtime complexity.

Example 1:
    Input: nums = [1,3,5,6], target = 5
    Output: 2

Example 2:
    Input: nums = [1,3,5,6], target = 2
    Output: 1

Example 3:
    Input: nums = [1,3,5,6], target = 7
    Output: 4

Example 4:
    Input: nums = [1,3,5,6], target = 0
    Output: 0

Example 5:
    Input: nums = [1], target = 0
    Output: 0

Constraints:
  * 1 <= nums.length <= 10^4
  * -10^4 <= nums[i] <= 10^4
  * nums contains distinct values sorted in ascending order.
  * -10^4 <= target <= 10^4
"""

from typing import List


class Solution:
    """ Search Insert Position """

    def searchInsert(self, nums: List[int], target: int) -> int:
        """ Решение задачи """

        left, right = 0, len(nums) - 1

        while left <= right:
            guess = (right + left) // 2
            if nums[guess] < target:
                left = guess + 1
            elif nums[guess] > target:
                right = guess - 1
            else:
                return guess

        return left


def test_solution():
    """ Тестирование задачи """

    solution = Solution()

    assert solution.searchInsert([1, 3, 5, 6], 5) == 2
    assert solution.searchInsert([1, 3, 5, 6], 2) == 1
    assert solution.searchInsert([1, 3, 5, 6], 7) == 4
    assert solution.searchInsert([1, 3, 5, 6], 0) == 0
    assert solution.searchInsert([1], 0) == 0


if __name__ == '__main__':
    test_solution()
