from bisect import bisect_left


class Solution:
    def guessNumber(self, n: int) -> int:
        return bisect_left(
            range(1, n + 1),
            0,
            key=lambda number: -guess(number),
        ) + 1
