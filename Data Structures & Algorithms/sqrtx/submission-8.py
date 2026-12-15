from bisect import bisect_right


class Solution:
    def mySqrt(self, x: int) -> int:
        root = (
            bisect_right(
                range(x + 1),
                x,
                key=lambda candidate: candidate * candidate,
            )
            - 1
        )

        return root
