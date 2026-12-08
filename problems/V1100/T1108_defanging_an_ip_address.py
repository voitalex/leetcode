""" 1108. Defanging an IP Address

Given a valid (IPv4) IP address, return a defanged version of that IP address.

A defanged IP address replaces every period "." with "[.]".

Example 1:
    Input: address = "1.1.1.1"
    Output: "1[.]1[.]1[.]1"

Example 2:
    Input: address = "255.100.50.0"
    Output: "255[.]100[.]50[.]0"

Constraints:
    The given address is a valid IPv4 address.
"""


class Solution:
    """ Defanging an IP Address """

    def defangIPaddr(self, address: str) -> str:
        """ Решение задачи """
        return address.replace('.', '[.]')


def test_solution():
    """ Тестирование задачи """

    solution = Solution()

    assert solution.defangIPaddr("1.1.1.1") == "1[.]1[.]1[.]1"
    assert solution.defangIPaddr("255.100.50.0") == "255[.]100[.]50[.]0"


if __name__ == '__main__':
    test_solution()
