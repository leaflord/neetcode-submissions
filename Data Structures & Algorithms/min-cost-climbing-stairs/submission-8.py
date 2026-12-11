class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        cache = dict()
        def dfs(i):
            if i >= len(cost): return 0
            if i not in cache:
                currcost = 0 if i == -1 else cost[i]
                cache[i] = currcost + min(dfs(i + 1), dfs(i + 2))
            return cache[i]
        return dfs(-1)