from collections import deque


def solution(N, K):
    queue = deque(range(1, N + 1))

    while len(queue) > 1:
        # 큐를 한 바퀴 돌면 순서가 같으므로 남은 칸만 회전한다.
        queue.rotate(-((K - 1) % len(queue)))
        queue.popleft()

    return queue[0]


def main():
    # 책의 예제 입력값으로 바꿔서 실행하세요.
    N = 5
    K = 2
    print(solution(N, K))


if __name__ == "__main__":
    main()
