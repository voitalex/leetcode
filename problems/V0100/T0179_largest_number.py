""" 0179. Largest Number

Given a list of non-negative integers nums, arrange them such that they form the largest number and return it.

Since the result may be very large, so you need to return a string instead of an integer.

Example 1:
    Input: nums = [10,2]
    Output: "210"

Example 2:
    Input: nums = [3,30,34,5,9]
    Output: "9534330"

Constraints:
  * 1 <= nums.length <= 100
  * 0 <= nums[i] <= 10^9
"""

from functools import cmp_to_key
from typing import List


class Solution:
    """ Largest Number """

    def largestNumber(self, nums: List[int]) -> str:
        """ Решение задачи """

        def comparator(first: str, second: str) -> int:
            # Число first должно идти перед second, если конкатенация first+second больше
            return (first + second < second + first) - (first + second > second + first)

        result = ''.join(sorted(map(str, nums), key=cmp_to_key(comparator)))

        # Если все числа нули, результатом будет один ноль
        return result.lstrip('0') or '0'


def test_solution():
    """ Тестирование задачи """

    solution = Solution()

    assert solution.largestNumber([10, 2]) == "210"
    assert solution.largestNumber([3, 30, 34, 5, 9]) == "9534330"


if __name__ == '__main__':
    test_solution()
