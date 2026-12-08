class Solution:
    def mySqrt(self, x: int) -> int:
        if x < 2:
            return x

        estimate = x

        while estimate * estimate > x:
            estimate = (estimate + x // estimate) // 2

        return estimate
