class Solution:
    def myPow(self, x: float, n: int) -> float:
        """
         In (x^n), if x is 0, we return 0. If n is 0, we return 1, as any number raised to the power of 0 is 1. Otherwise, we compute (x^(n/2)) recursively and square the result. If n is odd, we multiply the final result by x. What should be the logic if n is negative? 
        """
        if x == 0.0:
            return 0.0
        elif x == 1.0 or n == 0:
            return 1.0
        def pew(x, n):
            if n < 0:
                return pew(1/x, -n)
            if n == 1:
                return x
            res = 1 if n % 2 == 0 else x
            tmp = pew(x, n // 2)
            return res * tmp * tmp
        return pew(x, n)