def solution(s):
    pairs = {
        ")": "(",
        "}": "{",
        "]": "["
    }
    stack = []

    for ch in s:
        if ch in "({[":
            stack.append(ch)
        else:
            if stack == []:
                return False
            
            
            if stack[-1] != pairs[ch]:
                return False

            stack.pop()
        
    if stack != []:
        return False
    else:
        return True
def main():
    
    s = "[)()]"
    count = 0

    for _ in range(len(s)):
        if solution(s):
            count += 1
        s = s[1:]+s[0]

    print(count)
    # solution("[](){}")

    # solution("}]()[{")
    # solution("[)()]")
    # solution("}}}")


if __name__ == "__main__":
    main()
