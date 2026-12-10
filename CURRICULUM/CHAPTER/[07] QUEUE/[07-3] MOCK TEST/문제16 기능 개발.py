from collections import deque
def solution(progresses, speeds):

    days = deque()
    remain_progress = deque()
    remain_day = deque()

    remain_progress = deque([ int(100-progresses[i]) for i in range(len(progresses))])
    
    for i in range(len(progresses)):
        if remain_progress[i] % speeds[i] == 0:
            remain_day.append(remain_progress[i] // speeds[i])
        else:
            remain_day.append(remain_progress[i] // speeds[i] + 1)

    count = 0
    result = []
    days = remain_day[0]

    for i in range(len(remain_progress)):
        if days >= remain_day[i]:
            count += 1
        else:
            result.append(count)
            count = 1
            days = remain_day[i]

    result.append(count)

    return result
    
    # for d in days:
    #     if d >= days:



def main():
    progresses = [93, 30, 55]
    speeds = [1, 30, 5]
    
    print(solution(progresses, speeds))

if __name__ == "__main__":
    main()
