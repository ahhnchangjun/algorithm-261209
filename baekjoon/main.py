import sys


def solve():
    a, b = map(int, sys.stdin.readline().split())
    print(a + b)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8") as sample:
            sys.stdin = sample
            solve()
    else:
        solve()
