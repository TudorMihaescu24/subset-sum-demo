class SubsetSum:
    def __init__(self, S, T):
        self.S = S
        self.T = T
        self.dp = [[False] * (T + 1) for _ in range(len(S) + 1)]
        self.dp[0][0] = True

    def steps(self):
        for i in range(1, len(self.S) + 1):
            number = self.S[i - 1]

            for j in range(self.T + 1):
                value = self.compute_step(i, j)
                leave = (i - 1, j)
                take = (i - 1, j - number) if j >= number else None

                yield i, j, value, leave, take

    def compute_step(self, i, j):
        num = self.S[i - 1]
        leave = self.dp[i - 1][j]
        take = j >= num and self.dp[i - 1][j - num]
        self.dp[i][j] = leave or take
        return self.dp[i][j]

    def solve(self):
        for _ in self.steps():
            pass
        return self.dp[-1][self.T]

    def solution_path(self):
        if not self.dp[-1][self.T]:
            return None

        j = self.T
        path = [(len(self.S), j)]
        taken = []
        for i in range(len(self.S), 0, -1):
            if not self.dp[i - 1][j]:
                taken.append(i)
                j -= self.S[i - 1]
            path.append((i - 1, j))

        taken.reverse()
        return path, taken

    def find_subset(self):
        result = self.solution_path()
        if result is None:
            return None
        _, taken = result
        return [self.S[i - 1] for i in taken]
