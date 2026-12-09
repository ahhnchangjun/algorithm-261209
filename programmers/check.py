from solution import solution


cases = [(16, 6), (2554, 16)]
failed = False
for storey, expected in cases:
    actual = solution(storey)
    passed = actual == expected
    failed |= not passed
    status = "PASS" if passed else "FAIL"
    print(f"{status}: solution({storey}) = {actual} (expected {expected})")

if failed:
    raise SystemExit(1)
