def solution(board, moves):
    maps= [[] for _ in range(len(board))]
    for i in range(len(board[0])):
        for row in reversed(board):
            if row[i] != 0:
                maps[i].append(row[i])
       
    stack = []
    count = 0
    print(maps)
    for t in moves:
        column = maps[t - 1]
        if not column:
            continue

        reward = column.pop()

        if stack and stack[-1] == reward:
            stack.pop()
            count += 2

        else:
            stack.append(reward)

    return count        

def main():
    
    board = [[0,0,0,0,0],[0,0,1,0,3],[0,2,5,0,1],[4,2,4,4,2],[3,5,1,3,1]]
    moves = [1,5,3,5,1,2,1,4]

    print(solution(board, moves))


if __name__ == "__main__":
    main()
