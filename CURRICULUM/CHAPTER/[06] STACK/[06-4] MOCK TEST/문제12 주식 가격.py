def solution(s):
    n = len(s)
    stack = [0]
    answer = [0] * n

    for i in range(1, n):
        while stack and s[i] < s[stack[-1]]:
            j = stack.pop()
            answer[j] = i - j
            print(f"while 문에서의 i값: {i}")
        stack.append(i) 

    while stack:
        j = stack.pop()
        answer[j] = n - 1 - j
    return answer


def main():
    prices = [1, 2, 3, 2, 3]
    print(solution(prices))
if __name__ == "__main__":
    main()
