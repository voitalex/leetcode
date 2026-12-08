""" 0557. Reverse Words in a String III

Given a string s, reverse the order of characters in each word within a sentence while still preserving
whitespace and initial word order.

Example 1:
    Input: s = "Let's take LeetCode contest"
    Output: "s'teL ekat edoCteeL tsetnoc"

Example 2:
    Input: s = "God Ding"
    Output: "doG gniD"


Constraints:
    1 <= s.length <= 5 * 10^4
    s contains printable ASCII characters.
    s does not contain any leading or trailing spaces.
    There is at least one word in s.
    All the words in s are separated by a single space.

"""


class Solution:
    """ Reverse Words in a String III """

    def reverseWords(self, string: str) -> str:
        """ Решение задачи """

        words = (''.join(reversed(word)) for word in string.split(' '))
        return ' '.join(words)


def test_solution():
    """ Тестирование задачи """

    solution = Solution()

    assert solution.reverseWords("Let's take LeetCode contest") == "s'teL ekat edoCteeL tsetnoc"
    assert solution.reverseWords("God Ding") == "doG gniD"


if __name__ == '__main__':
    test_solution()
