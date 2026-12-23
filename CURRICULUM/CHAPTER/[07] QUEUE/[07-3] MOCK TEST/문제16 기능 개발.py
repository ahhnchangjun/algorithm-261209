def solution(progresses, speeds):
    result = []
    release_day = 0
    count = 0

    for progress, speed in zip(progresses, speeds, strict=True):
        completion_day = (100 - progress + speed - 1) // speed
        if completion_day > release_day:
            if count:
                result.append(count)
            release_day = completion_day
            count = 0
        count += 1

    if count:
        result.append(count)
    return result


def main():
    progresses = [93, 30, 55]
    speeds = [1, 30, 5]
    
    print(solution(progresses, speeds))

if __name__ == "__main__":
    main()
