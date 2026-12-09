def solution(s):

    stack = []

    for ch in s:
        if stack == []:
            stack.append(ch)
        else:
            if stack[-1] == ch:
                stack.pop()

    return len(stack) == 0


def main():
    # s = "baabaa"
    s = "cdcd"
    print(solution(s))
    return solution(s)

if __name__ == "__main__":
    main()
