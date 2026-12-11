from itertools import permutations, combinations
def solution(arr, target):
    combination_list = []
    for p in combinations(arr, 2):
        if sum(p) == target:
            return True

    return False    

def main():
    # 책의 예제 입력값으로 바꿔서 실행하세요.
    # arr = [1, 2, 3, 4, 8]
    # target = 6
    arr = [2, 3, 5, 9]
    target = 10
    print(solution(arr, target))


if __name__ == "__main__":
    main()
