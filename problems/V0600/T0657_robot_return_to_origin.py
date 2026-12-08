""" 0657. Robot Return to Origin

There is a robot starting at position (0, 0), the origin, on a 2D plane. Given a sequence of its moves,
judge if this robot ends up at (0, 0) after it completes its moves.

The move sequence is represented by a string, and the character moves[i] represents its ith move.
Valid moves are R (right), L (left), U (up), and D (down). If the robot returns to the origin
after it finishes all of its moves, return true. Otherwise, return false.

Note: The way that the robot is "facing" is irrelevant. "R" will always make the robot move to the right once,
"L" will always make it move left, etc. Also, assume that the magnitude of the robot's movement is the same
for each move.

Example 1:
    Input: moves = "UD"
    Output: true
    Explanation: The robot moves up once, and then down once. All moves have the same magnitude,
                 so it ended up at the origin where it started. Therefore, we return true.

Example 2:
    Input: moves = "LL"
    Output: false
    Explanation: The robot moves left twice. It ends up two "moves" to the left of the origin.
                 We return false because it is not at the origin at the end of its moves.

Example 3:
    Input: moves = "RRDD"
    Output: false

Example 4:
    Input: moves = "LDRRLRUULR"
    Output: false

Constraints:
    1 <= moves.length <= 2 * 10^4
    moves only contains the characters 'U', 'D', 'L' and 'R'.
"""


from dataclasses import dataclass


@dataclass(frozen=True)
class Position:
    """ Положение робота в пространстве """
    x: int
    y: int


class Solution:
    """ Robot Return to Origin """

    def start_position(self) -> Position:
        """ Возвращает координаты стартового положения """
        return Position(0, 0)

    def next_position(self, position: Position, move: str) -> Position:
        """ Возвращает следующее положение робота исхода из команды и текущего положения """

        dx, dy = {
            'D': (0, -1),
            'L': (-1, 0),
            'R': (1, 0),
            'U': (0, 1)
        }[move]

        return Position(position.x + dx, position.y + dy)

    def judgeCircle(self, moves):
        """ Решение задачи """

        position = self.start_position()
        for move in moves:
            position = self.next_position(position, move)

        return position == self.start_position()


def test_solution():
    """ Тестирование задачи """

    solution = Solution()

    assert solution.judgeCircle("UD") == True
    assert solution.judgeCircle("LL") == False
    assert solution.judgeCircle("RRDD") == False
    assert solution.judgeCircle("LDRRLRUULR") == False


if __name__ == '__main__':
    test_solution()
