class Solution:
    def guessNumber(self, n: int) -> int:
        position = 0
        jump = 1 << (n.bit_length() - 1)

        while jump > 0:
            candidate = position + jump

            if candidate <= n and guess(candidate) >= 0:
                position = candidate

            jump //= 2

        return position
