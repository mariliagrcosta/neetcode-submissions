class Solution:
    def mySqrt(self, x: int) -> int:
        if x < 2:
            return x

        root = 0
        bit = 1 << ((x.bit_length() - 1) // 2)

        while bit:
            candidate = root | bit

            if candidate * candidate <= x:
                root = candidate

            bit >>= 1

        return root
