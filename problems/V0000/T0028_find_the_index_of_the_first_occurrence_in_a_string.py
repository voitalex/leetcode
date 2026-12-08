""" 0028. Find the Index of the First Occurrence in a String

Given two strings needle and haystack, return the index of the first occurrence of needle in haystack,
or -1 if needle is not part of haystack.

Example 1:
    Input: haystack = "sadbutsad", needle = "sad"
    Output: 0
    Explanation: "sad" occurs at index 0 and 6. The first occurrence is at index 0, so we return 0.

Example 2:
    Input: haystack = "leetcode", needle = "leeto"
    Output: -1
    Explanation: "leeto" did not occur in "leetcode", so we return -1.

Constraints:
  * 1 <= haystack.length, needle.length <= 10^4
  * haystack and needle consist of only lowercase English characters.
"""


class Solution:
    """ Find the Index of the First Occurrence in a String """

    def strStr(self, haystack: str, needle: str) -> int:
        """ Решение задачи """

        if not needle:
            return 0

        return haystack.find(needle)


def test_solution():
    """ Тестирование задачи """

    solution = Solution()

    assert solution.strStr('sadbutsad', 'sad') == 0
    assert solution.strStr('leetcode', 'leeto') == -1


if __name__ == '__main__':
    test_solution()
