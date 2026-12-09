def solution(s):
    stack = []
    while s > 0:
        remainder = s % 2
        stack.append(str(remainder))
        s = s // 2
    print(stack)

    result = ""

    while stack != []:
        result += stack.pop()
    print(result)

def main():
    # 책의 예제 입력값으로 바꿔서 실행하세요.
    solution(10)
    solution(27)
    solution(12345)



if __name__ == "__main__":
    main()
