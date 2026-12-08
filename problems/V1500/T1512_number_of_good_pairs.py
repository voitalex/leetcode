""" 1512. Number of Good Pairs

Given an array of integers nums, return the number of good pairs.
A pair (i, j) is called good if nums[i] == nums[j] and i < j.

Example 1:
    Input: nums = [1,2,3,1,1,3]
    Output: 4
    Explanation: There are 4 good pairs (0,3), (0,4), (3,4), (2,5) 0-indexed.

Example 2:
    Input: nums = [1,1,1,1]
    Output: 6
    Explanation: Each pair in the array are good.

Example 3:
    Input: nums = [1,2,3]
    Output: 0

Constraints:
  * 1 <= nums.length <= 100
  * 1 <= nums[i] <= 100
"""

from typing import List


class Solution:
    """ Number of Good Pairs """

    def numIdenticalPairs(self, nums: List[int]) -> int:
        """ Решение задачи """

        result = 0
        for o_index, o_value in enumerate(nums):
            for i_index, i_value in enumerate(nums):
                if o_index < i_index and o_value == i_value:
                    result += 1

        return result


def test_solution():
    """ Тестирование задачи """

    solution = Solution()

    assert solution.numIdenticalPairs([1, 2, 3, 1, 1, 3]) == 4
    assert solution.numIdenticalPairs([1, 1, 1, 1]) == 6
    assert solution.numIdenticalPairs([1, 2, 3]) == 0


if __name__ == '__main__':
    test_solution()
