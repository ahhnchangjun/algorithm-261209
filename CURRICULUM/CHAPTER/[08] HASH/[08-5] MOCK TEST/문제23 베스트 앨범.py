def solution(genres, plays):

    genres_dict = {}
    play_dict = {}

    for i in range(len(genres)):
        genre = genres[i]
        play = plays[i]
        if genre not in genres_dict:
            genres_dict[genre] = [ ]
            play_dict[genre] = 0
        genres_dict[genre].append((i, play))
        play_dict[genre] += play

    sorted_genres = sorted(play_dict.items(), key=lambda x: (x[1]), reverse=True)
    answer = []
    for genre, _ in sorted_genres:
        sorted_play = sorted(genres_dict[genre], key=lambda x : (-x[1], x[0]))
        answer.extend([idx for idx, _ in sorted_play[:2]])

    return answer


def main():
    # 책의 예제 입력값으로 바꿔서 실행하세요.
    genres = ["classic", "pop", "classic", "classic", "pop"]
    plays = [500, 600, 150, 800, 2500]

    result = solution(genres, plays)
    print(result)

    # 동률이면 고유 번호가 작은 곡을 먼저 고르고, 장르마다 최대 두 곡을 고른다.
    assert solution(
        ["solo", "rock", "rock", "pop", "rock", "pop"],
        [40, 10, 10, 12, 10, 9],
    ) == [0, 1, 2, 3, 5]



if __name__ == "__main__":
    main()
