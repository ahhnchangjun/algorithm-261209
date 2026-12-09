def solution(s):
    stack = []

    for ch in s:
        if ch == '(':
            stack.append(ch)
        else:
            if stack[-1] == '(':
                stack.pop()
            else:
                return False 

    if stack != []:
        return False
    else:
        return True
    
    


if __name__ == "__main__":
    print(solution("(())()"))
    print(solution("((())()"))
    print(solution("((((()))))"))
    print(solution("(((())()()"))