""" 0007. Reverse Integer

Given a signed 32-bit integer x, return x with its digits reversed. If reversing x causes the value
to go outside the signed 32-bit integer range [-2^31, 2^31 - 1], then return 0.

Assume the environment does not allow you to store 64-bit integers (signed or unsigned).

Example 1:
    Input: x = 123
    Output: 321

Example 2:
    Input: x = -123
    Output: -321

Example 3:
    Input: x = 120
    Output: 21

Example 4:
    Input: x = 0
    Output: 0

Constraints:
  * -2^31 <= x <= 2^31 - 1
"""


class Solution:
    """ Reverse Integer """

    def reverse(self, x: int) -> int:
        """ Решение задачи """

        sign = 1 if x >= 0 else -1
        result = sign * int(str(abs(x))[::-1])

        if -1 * (2**31) <= result <= (2**31) - 1:
            return result

        return 0


def test_solution():
    """ Тестирование задачи """

    solution = Solution()

    assert solution.reverse(123) == 321
    assert solution.reverse(-123) == -321
    assert solution.reverse(120) == 21
    assert solution.reverse(0) == 0


if __name__ == '__main__':
    test_solution()
