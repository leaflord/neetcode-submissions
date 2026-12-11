class Solution:
    def climbStairs(self, n: int) -> int:
        cache = dict()
        def fn(n):
            if n == 1: return 1
            elif n == 2: return 2
            if n not in cache: cache[n] = fn(n - 1) + fn(n - 2)
            return cache[n]
        return fn(n)