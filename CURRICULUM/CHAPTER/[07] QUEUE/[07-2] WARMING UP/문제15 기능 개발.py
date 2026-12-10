from collections import deque
def solution(N, K):
    queue = deque()
    
    for i in range(1, N+1):
        queue.append(i)

    while len(queue) > 1:
        for _ in range(K - 1):
            queue.append(queue.popleft())
            
        queue.popleft()

    return queue[0]
        


def main():
    # 책의 예제 입력값으로 바꿔서 실행하세요.
    N = 5
    K = 2
    print(solution(N, K))


if __name__ == "__main__":
    main()
