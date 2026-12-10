# 다음 코드는 구현은 맞게했지만, insert와 del 부분에서 list는 하나를 지우면 뒤에 요소들을 다 앞으로 당겨야하기 때문에 효율성이 어긋나게되어 있음 
# def solution(n, k, cmd):
#     chart = []
    
#     for i in range(n):
#         chart.append(i)

#     cmd_list = []

#     for p in cmd:
#         data = p.split()
#         cmd_list.append(data)

#     stack = []
#     # print(cmd_list)
#     for dirs in cmd:
#         data = dirs
#         if data[0] == "U":
#             d1, d2 = data.split()
#             k -= int(d2)
#             # print(f"data = U 으로 인한 data[1] = {d2} 을 빼줘야해서 k = {k}")

#         elif data[0] == "D":
#             d1, d2 = data.split()
#             k += int(d2)
#             # print(f"data = D 으로 인해 data[1] = {d2} 을 더해줘야해서 k = {k}")

#         elif data[0] == "C":
#             stack.append((k, chart[k]))
#             del chart[k]

#             if k == len(chart):
#                 k -= 1
        
#         elif data[0] == "Z":
#             j, value = stack.pop()
#             # print(f"data = Z 으로 인해 j = {j}")
#             chart.insert(j, value)
#             # print(f"chart를 insert해서 {chart}")
#             if j <= k:
#                 k += 1
        
#             # print(f"data = C 로 인해 {k}는 지우고, stack에 k를 추가")
#             # print(f"추가된 stack은 = {stack}")
    
#     result = ["O"] * n
#     for j, value in stack:
#         result[value] = "X"

#     return "".join(result)
# def main():
#     n = 8
#     k = 2
#     # cmd = ["D 2","C","U 3","C","D 4","C","U 2","Z","Z"]
#     cmd = ["D 2","C","U 3","C","D 4","C","U 2","Z","Z","U 1","C"]
#     print(solution(n, k, cmd))

# if __name__ == "__main__":
#     main()

# 효율성을 고려한 이중리스트로 수행

def solution(n, k, cmd):
    prev = [i - 1 for i in range(n)]
    next = [i + 1 for i in range(n)]

    stack = []
    result = ["O"] * n

    for data in cmd:
        if data[0] == "U":
            d1, d2 = data.split()

            for _ in range(int(d2)):
                k = prev[k]

        elif data[0] == "D":
            d1, d2 = data.split()

            for _ in range(int(d2)):
                k = next[k]

        elif data[0] == "C":
            p = prev[k]
            q = next[k]

            stack.append((p, k, q))
            result[k] = "X"

            if p != -1:
                next[p] = q

            if q != n:
                prev[q] = p

            if q == n:
                k = p
            else:
                k = q
        elif data[0] == "Z":
            p, j, q = stack.pop()
            result[j] = "O"

            if p != -1:
                next[p] = j

            if q != n:
                prev[q] = j
                
    return "".join(result)

def main():
    n = 8
    k = 2
    # cmd = ["D 2","C","U 3","C","D 4","C","U 2","Z","Z"]
    cmd = ["D 2","C","U 3","C","D 4","C","U 2","Z","Z","U 1","C"]
    print(solution(n, k, cmd))

if __name__ == "__main__":
    main()

