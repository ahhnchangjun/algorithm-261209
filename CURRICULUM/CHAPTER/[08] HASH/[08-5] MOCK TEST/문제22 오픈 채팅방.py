def solution(record):
    record_list = []
    for data in record:
        record_list.append(data.split())
        # record_list.append([status, user_id, user_name])
    user_database = {}
    user_record = []

    for data in record_list:

        if data[0] == 'Enter':
            user_record.append([data[0], data[1]])
            user_database[data[1]] = data[2]
        elif data[0] == "Leave":
            user_record.append([data[0], data[1]])
        elif data[0] == "Change":
            user_database[data[1]] = data[2]
    answer = []
    for data in user_record:

        if data[0] == 'Enter':
            answer.append(f"{user_database[data[1]]}님이 들어왔습니다.")

        elif data[0] == "Leave":
            answer.append(f"{user_database[data[1]]}님이 나갔습니다.")
    return answer


    


def main():
    record = ["Enter uid1234 Muzi", "Enter uid4567 Prodo","Leave uid1234","Enter uid1234 Prodo","Change uid4567 Ryan"]
    result = solution(record)
    print(result)


if __name__ == "__main__":
    main()
