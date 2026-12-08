""" 0709. To Lower Case

Given a string s, return the string after replacing every uppercase letter with the same lowercase letter.

Example 1:
    Input: s = "Hello"
    Output: "hello"

Example 2:
    Input: s = "here"
    Output: "here"

Example 3:
    Input: s = "LOVELY"
    Output: "lovely"

Constraints:
  * 1 <= s.length <= 100
  * s consists of printable ASCII characters.
"""


class Solution:
    """ To Lower Case """

    def toLowerCase(self, string: str) -> str:
        """ Решение задачи """

        return string.lower()


def test_solution():
    """ Тестирование задачи """

    solution = Solution()

    assert solution.toLowerCase("Hello") == "hello"
    assert solution.toLowerCase("here") == "here"
    assert solution.toLowerCase("LOVELY") == "lovely"


if __name__ == '__main__':
    test_solution()
