import random
import time
from typing import Optional

from util.profiler import Profiler, SCALE_LOG


def subset_sum_sequential(
        S: list[int],
        T: int,
        op: Optional[Profiler.Operation] = None):
    n = len(S)
    for mask in range(1 << n):
        total = 0
        if op: op.count()
        for i in range(n):
            if op: op.count()
            if mask & (1 << i):
                total += S[i]
                if op: op.count()
        if op: op.count()
        if total == T:
            return [S[i] for i in range(n) if mask & (1 << i)]
    return None

def subset_sum_dp(
        S: list[int],
        T: int,
        op: Optional[Profiler.Operation] = None):
    n = len(S)
    dp = [[False] * (T + 1) for _ in range(n + 1)]
    if op: op.count((n + 1) * (T + 1))
    dp[0][0] = True
    if op: op.count()

    for i in range(1, n + 1):
        num = S[i - 1]
        for j in range(T + 1):
            dp[i][j] = dp[i - 1][j]
            if op: op.count(2)
            if op: op.count()
            if j >= num and dp[i - 1][j - num]:
                dp[i][j] = True
                if op: op.count(2)

    if op: op.count()
    if not dp[n][T]:
        return None

    subset = []
    j = T
    for i in range(n, 0, -1):
        if op: op.count()
        if not dp[i - 1][j]:
            subset.append(S[i - 1])
            j -= S[i - 1]
            if op: op.count(2)
    subset.reverse()
    return subset


def demo():
    S = [3, 34, 4, 12, 5, 2]
    for T in (9, 30):
        print(f"S = {S}, T = {T}")
        print(f"  sequential: {subset_sum_sequential(S, T)}")
        print(f"  dp:         {subset_sum_dp(S, T)}")


def worst_case_input(n: int, T: int):
    low = max(1, T // (2 * n))
    return [random.randint(low, 3 * low) * 2 for _ in range(n)]


NR_TESTS = 3


def timed(p: Profiler, name: str, size: int, group: str, fn, *args):
    start = time.perf_counter()
    fn(*args)
    p.addTime(name, size, (time.perf_counter() - start) / NR_TESTS, group=group)


def performance():
    p = Profiler("SubsetSum")

    N_MAX = 18
    T_FIXED = 1001
    for n in range(1, N_MAX + 1):
        print(f"\rvary n: {n} / {N_MAX}", end="")
        op1 = p.createOperation("sequential", n, group="ops, vary n (T=1001)")
        op2 = p.createOperation("dp", n, group="ops, vary n (T=1001)")
        for _ in range(NR_TESTS):
            S = worst_case_input(n, T_FIXED)
            subset_sum_sequential(S, T_FIXED, op1)
            subset_sum_dp(S, T_FIXED, op2)
            timed(p, "sequential", n, "time [s], vary n (T=1001)", subset_sum_sequential, S, T_FIXED)
            timed(p, "dp", n, "time [s], vary n (T=1001)", subset_sum_dp, S, T_FIXED)
        op1.divide(NR_TESTS)
        op2.divide(NR_TESTS)
    print()

    N_FIXED = 12
    T_MAX = 20001
    T_INCREMENT = 1000
    for T in range(1, T_MAX + 1, T_INCREMENT):
        print(f"\rvary T: {T} / {T_MAX}", end="")
        op1 = p.createOperation("sequential", T, group="ops, vary T (n=12)")
        op2 = p.createOperation("dp", T, group="ops, vary T (n=12)")
        for _ in range(NR_TESTS):
            S = worst_case_input(N_FIXED, T)
            subset_sum_sequential(S, T, op1)
            subset_sum_dp(S, T, op2)
            timed(p, "sequential", T, "time [s], vary T (n=12)", subset_sum_sequential, S, T)
            timed(p, "dp", T, "time [s], vary T (n=12)", subset_sum_dp, S, T)
        op1.divide(NR_TESTS)
        op2.divide(NR_TESTS)
    print()

    p.setScale("ops, vary n (T=1001)", SCALE_LOG)
    p.setScale("time [s], vary n (T=1001)", SCALE_LOG)
    p.setScale("time [s], vary T (n=12)", SCALE_LOG)
    p.setNrColumns(2)
    p.report()


if __name__ == "__main__":
    demo()
    performance()
