""" 0324. Wiggle Sort II

Given an integer array nums, reorder it such that nums[0] < nums[1] > nums[2] < nums[3] ....

You may assume the input array always has a valid answer.

Example 1:
    Input: nums = [1,5,1,1,6,4]
    Output: [1,6,1,5,1,4]
    Explanation: [1,4,1,5,1,6] is also accepted.

Example 2:
    Input: nums = [1,3,2,2,3,1]
    Output: [2,3,1,3,1,2]

Constraints:
  * 1 <= nums.length <= 5 * 10^4
  * 0 <= nums[i] <= 5000
  * It is guaranteed that there will be an answer for the given input nums.
"""

from typing import List


class Solution:
    """ Wiggle Sort II """

    def wiggleSort(self, nums: List[int]) -> None:
        """ Решение задачи """

        # Сортировка массива и раскладка по местам: меньшая половина на чётные позиции,
        # большая половина на нечётные, в обратном порядке, чтобы равные не оказались соседями
        sorted_nums = sorted(nums)
        half = (len(nums) + 1) // 2

        nums[::2] = sorted_nums[:half][::-1]
        nums[1::2] = sorted_nums[half:][::-1]


def test_solution():
    """ Тестирование задачи """

    solution = Solution()

    # Ответ не единственный, поэтому проверяем свойство чередования nums[0] < nums[1] > nums[2] < ...
    nums = [1, 5, 1, 1, 6, 4]
    solution.wiggleSort(nums)
    assert sorted(nums) == [1, 1, 1, 4, 5, 6]
    assert all(
        nums[i] < nums[i + 1] if i % 2 == 0 else nums[i] > nums[i + 1] for i in range(len(nums) - 1)
    )

    nums = [1, 3, 2, 2, 3, 1]
    solution.wiggleSort(nums)
    assert sorted(nums) == [1, 1, 2, 2, 3, 3]
    assert all(
        nums[i] < nums[i + 1] if i % 2 == 0 else nums[i] > nums[i + 1] for i in range(len(nums) - 1)
    )


if __name__ == '__main__':
    test_solution()
