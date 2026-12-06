"""
[보충 학습] 스택의 응용 - 강의 PPT 3.2절 보충, 연습문제 3-45, 3-47, 3-50 관련

1) 괄호 짝 검사          : 여는 괄호는 push, 닫는 괄호가 오면 pop 해서 짝을 확인
2) 중위 -> 후위 표기 변환 : 연산자 우선순위를 스택으로 관리 (Dijkstra 의 shunting-yard 알고리즘)
3) 후위 표기식 계산      : 피연산자는 push, 연산자가 오면 두 개를 pop 해 계산 후 push
4) 오큰수 (단조 스택)    : 각 원소의 오른쪽에서 처음 만나는 더 큰 수 - 대회 단골 (백준 17298)
"""

PAIRS = {')': '(', ']': '[', '}': '{'}
PRIORITY = {'+': 1, '-': 1, '*': 2, '/': 2}


def is_balanced(expression: str) -> bool:
    """괄호의 짝이 올바르면 True"""
    stack = []
    for char in expression:
        if char in '([{':
            stack.append(char)
        elif char in PAIRS:
            if not stack or stack.pop() != PAIRS[char]:
                return False            # 닫을 괄호가 없거나 종류가 다름
    return not stack                    # 남은 여는 괄호가 있으면 False


def infix_to_postfix(tokens: list) -> list:
    """중위 표기 토큰 리스트를 후위 표기 토큰 리스트로 바꾼다. 예) ['3','+','4','*','2'] -> ['3','4','2','*','+']"""
    output, operators = [], []
    for token in tokens:
        if token == '(':
            operators.append(token)
        elif token == ')':
            while operators[-1] != '(':
                output.append(operators.pop())
            operators.pop()                         # '(' 버리기
        elif token in PRIORITY:
            # 스택 위의 연산자가 우선순위가 같거나 높으면 먼저 내보낸다 (왼쪽 결합)
            while operators and operators[-1] != '(' and PRIORITY[operators[-1]] >= PRIORITY[token]:
                output.append(operators.pop())
            operators.append(token)
        else:
            output.append(token)                    # 피연산자
    while operators:
        output.append(operators.pop())
    return output


def evaluate_postfix(tokens: list) -> float:
    """후위 표기식을 계산한다."""
    stack = []
    for token in tokens:
        if token in PRIORITY:
            right = stack.pop()          # 나중에 들어간 것이 오른쪽 피연산자 (순서 주의)
            left = stack.pop()
            if token == '+':
                stack.append(left + right)
            elif token == '-':
                stack.append(left - right)
            elif token == '*':
                stack.append(left * right)
            else:
                stack.append(left / right)
        else:
            stack.append(float(token))
    return stack.pop()


def next_greater(values: list) -> list:
    """각 원소의 오른쪽에 있는 첫 번째 더 큰 수. 없으면 -1. O(N)"""
    answer = [-1] * len(values)
    waiting = []                         # 아직 답을 못 찾은 인덱스 (값이 감소하는 순서로 쌓임)
    for index, value in enumerate(values):
        while waiting and values[waiting[-1]] < value:
            answer[waiting.pop()] = value
        waiting.append(index)
    return answer


if __name__ == "__main__":
    print(is_balanced('{[()()]}'), is_balanced('([)]'))        # True False
    postfix = infix_to_postfix(list('(3+4)*2-8/4'))
    print(' '.join(postfix))                                     # 3 4 + 2 * 8 4 / -
    print(evaluate_postfix(postfix))                             # 12.0
    print(next_greater([3, 5, 2, 7]))                            # [5, 7, 7, -1]
