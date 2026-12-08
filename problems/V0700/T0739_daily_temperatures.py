""" 0739. Daily Temperatures

Given an array of integers temperatures represents the daily temperatures, return an array answer such that
answer[i] is the number of days you have to wait after the ith day to get a warmer temperature. If there is
no future day for which this is possible, keep answer[i] == 0 instead.

Example 1:
    Input: temperatures = [73,74,75,71,69,72,76,73]
    Output: [1,1,4,2,1,1,0,0]

Example 2:
    Input: temperatures = [30,40,50,60]
    Output: [1,1,1,0]

Example 3:
    Input: temperatures = [30,60,90]
    Output: [1,1,0]

Constraints:
  * 1 <= temperatures.length <= 10^5
  * 30 <= temperatures[i] <= 100
"""

class Solution(object):
    """ Daily Temperatures """

    def dailyTemperatures(self, temperatures):
        """ Решение задачи """

        answer = [0] * len(temperatures)
        stack = []

        for index, temperature in enumerate(temperatures):

            # Снимаем со стека дни с более низкой температурой
            while stack and temperatures[stack[-1]] < temperature:
                prev_index = stack.pop()
                answer[prev_index] = index - prev_index

            stack.append(index)

        return answer


def test_solution():
    """ Тестирование задачи """

    solution = Solution()

    assert solution.dailyTemperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert solution.dailyTemperatures([30, 40, 50, 60]) == [1, 1, 1, 0]
    assert solution.dailyTemperatures([30, 60, 90]) == [1, 1, 0]


if __name__ == '__main__':
    test_solution()
