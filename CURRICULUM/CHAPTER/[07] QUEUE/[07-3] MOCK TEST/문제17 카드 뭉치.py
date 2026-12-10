from collections import deque
def solution(cards1, cards2, goal):
    c1 = deque(cards1)
    c2 = deque(cards2)
    g = deque(goal)

    while g:
        if c1 and c1[0] == g[0]:
            c1.popleft()
            g.popleft()

        elif c2 and c2[0] == g[0]:
            c2.popleft()
            g.popleft()

        else:
            break

    return "Yes" if not g else "No"

    


def main():
    # cards1 = ["i", "drink", "water"]
    cards2 = ["want", "to"]
    cards1 = ["i", "water", "drink"]
    
    goal = ["i", "want", "to", "drink", "water"]
    print(solution(cards1, cards2, goal))


if __name__ == "__main__":
    main()
