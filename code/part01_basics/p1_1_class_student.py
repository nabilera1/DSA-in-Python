"""
[프로그램 1-1] 클래스 기초 - 학생(Student) 클래스

학습 목표
- 클래스(class)는 '데이터(속성)'와 '그 데이터를 다루는 연산(메서드)'을 하나로 묶는 틀이다.
- 자료구조를 배울 때 노드(Node), 리스트(List), 트리(Tree) 등을 모두 클래스로 만든다.
  따라서 클래스의 생성자(__init__)와 self의 의미를 먼저 정확히 이해해야 한다.

원본 코드와 달라진 점
- 매개변수 이름 id 는 파이썬 내장 함수 id() 와 이름이 같아 혼동될 수 있으므로 student_id 로 바꾸었다.
"""


class Student:
    """학생 한 명의 이름과 학번을 저장하는 클래스"""

    def __init__(self, name: str, student_id: int):
        # 생성자: 객체가 만들어질 때 자동으로 한 번 호출된다.
        # self 는 '지금 만들어지고 있는 바로 그 객체'를 가리킨다.
        self.name = name                # 속성 1: 이름
        self.student_id = student_id    # 속성 2: 학번

    def get_name(self) -> str:
        """이름을 반환하는 메서드"""
        return self.name

    def get_id(self) -> int:
        """학번을 반환하는 메서드"""
        return self.student_id


if __name__ == "__main__":
    best_student = Student('Lee', 101)   # Student 객체 하나 생성
    print(best_student.get_name())       # Lee
    print(best_student.get_id())         # 101
