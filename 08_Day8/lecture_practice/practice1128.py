#예외처리
#예외의 전파

# def a():
#     print(1)
#     raise RuntimeError

# def b():
#     print(2)
#     a()
#     print(3)

# def c():
#     print(4)
#     b()
#     print(5)

# c()

#예외가 어디서 발생하더라도
#잡아낼 수 있는 적절한 위치애 try 배치

#의도적으로 하위 계층의 오류를 방치하여 상위 계층에서
#오류를 한번에 잡아낼 수도 있다.

# except Exception: 구문은 상위에 두게될 경우
# 모든 에러처리를 가져가버린다. 최하위에 두어야한다.


# try :
#     a = int(input())
#     b = int(input())
#     print(a / b)
# except (ZeroDivisionError, TypeError):
#     print("에러")
# except에 튜플사용 가능


# 에러 커스터마이징
# try:
#     raise Exception("Something wrong", 42)
# except Exception as e:
#     print(type(e))
#     print(e.args)
#     print(e)
#     msg, code = e.args
#     print(msg)
#     print(code)


#예외 연쇄 (Exception Chaining)
#from e
#디테일한 예외 원인을 알려준다.
#__cause__ 변수에 담긴다.
#에러를 연쇄 반응 시킬때,
# 최종 예외와 원인 예외를 따로 

# try:
#     a = int(input())
# except ValueError as e:
#     raise RuntimeError from e

# try:
#     b = int(input())
# except ValueError:
#     raise # 강제 에러 전파


##############실무###############

# class UserException(Exception):
#     """유저 관련 최상위 에러"""
#     pass

# class UserGenderError(UserException):
#     """유저 Gender 오입력 에러"""
#     pass

# class UserAgeError(UserException):
#     """유저 Age 오입력 에러"""
#     pass

# class BlogException(Exception):
#     pass

# try:
#     raise UserAgeError("")
# except UserException:
#     print("유저관련 에러")
# except BlogException:
#     print("블로그관련 에러")

#####################

#클래스 메서드
#대안 생성자 만들기

# class User:
#     def __init__(self, name, is_admin=False):
#         self.name = name
#         self.is_admin = is_admin

#     @classmethod
#     def from_admin(cls, name): # 대안 생성자
#         return cls(name, is_admin=True)     #is_admin 권한 부여


# u1 = User("Alice")
# u2 = User.from_admin("Root")


######################

#정적 메서드
# 인스턴스 메서드는 인스턴스 생성시마다 메서드 메모리를 따로 잡아먹는다.
# 정적 메서드는 이러한 메모리를 줄이기위해 사용된다.
# 클래스와 관련된 개념 함수라 공통적으로 사용하지만, 개별적으로는 필요없을때
# 유지보수 관점에서 별로 좋지않아 사용은 지양한다.


# class MathUtil:
#     @staticmethod
#     def is_even(n: int) -> bool:
#         return n % 2 == 0
    
# print(MathUtil.is_even(10))


########################

#특수 메서드( 매직 메서드 )
#__repr__, __str__

# class Point:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y
    
#     def __repr__(self):
#         return f"Point(x={self.x!r}, y={self.x!r})"
    
#     def __str__(self):
#         return f""
    


# __len__ __getitem__

# class TodoList:
#     def __init__(self, *items):
#         self._items = list(items)

#     def __len__(self):
#         return len(self._items)
    
#     def __getitem__(self, index): # 클래스를 배열처럼 사용할 수 있도록
#         return self._items[index] # todo[0], todo[1]

#     def __iter__(self):            # 클래스를 for문의 이터레이터로 사용할 수 있도록
#         for item in self._items:    # for items in todos:
#             yield item              #       print(item)


# todos = TodoList("공부", "운동", "청소")

# print(todos[0])

# for item in todos:
#     print(item)


# __lt__, __repr__


# class Player:
#     def __init__(self, name, score):
#         self.name = name
#         self.score = score

#     def __repr__(self): # 디버깅할때 유용
#         return f"(__repr__) Player({self.name!r}, score={self.score})"
#     #대화형 셀에서 print를 사용할 때 출력함수

#     def __str__(self): # 사용자에게 유용
#         return f"(__str__) Player({self.name!r}, score={self.score})"
#     #프로그램 실행 시 print를 사용할 때 출력함수

#     def __lt__(self, other): # 비교연산자를 사용할 수 있도록
#         return self.score < other.score # little의 약어 lt, 정렬할때 사용 가능


# player = [
#     Player("Alice", 50),
#     Player("Bob", 80),
#     Player("Carol", 70)
# ]

# player.sort()
# print(player)


################################
# 접근제어자
# public, protacted, private

# a, _a, __a

# @property

# class Temperature:
#     def __init__(self, celsius):
#         self.celsius = celsius

#     @property # 인스턴스 변수처럼 취급됨
#     def celsius(self): # getter
#         return self._celsius

#     @celsius.setter # setter
#     def celsius(self, value):
#         if value < -273.15:
#             raise
#         self._celsius = value

#     @property
#     def fahrenheit(self): # 읽기 전용 속성
#         return self._celsius * 9 / 5 + 32

#############################################
# 모듈 & 패키지

# import mypackage.mymath
# import sys

# for p in sys.path: # 이 경로 순으로 탐색하여
#     print(p)       # mypackage에 mymath가 있는지 확인하고
#                    # 모듈을 가져온다.
#############################################
# 가상환경

# 전역 파이썬에 마구잡이로 설치하지 말고
# 가상 환경의 파이썬(.venv) 에 설치하여 사용
# 1. 가상환경 만들기!

#     ```bash
#     python -m venv .venv
#     ```

# 2. 가상환경 활성화!

#     ```bash
#     # macOS / Linux (bash, zsh 기준)
#     source .venv/bin/activate

#     # Windows (cmd)
#     .venv\Scripts\activate.bat
#     ```

# 3. 가상환경?!

#     ```bash
#     which python
#     # .../your_project/.venv/bin/python (macOS/Linux 예시)
#     ```

# 4. **`pip install`로 외부 패키지 설치**

#     ```bash
#     pip install requests
#     pip install numpy
#     ```

#     - 이제 이 가상환경 안에서는 `requests`, `numpy`를 import 가능

#     ```python
#     import requests
#     import numpy as np
#     ```
#########################################
# 콜백 함수

# def apply_operation(a, b, op) # op가 콜백함수
#     return op(a, b)

###########################################
# 데코레이터
# 함수를 인자로 받고 새로운 함수를 리턴하는 함수

# syntax suger


# from functools import wraps
# def deco(func):
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         print("a")
#         result = func(*args, **kwargs)
#         print("b")
#         return result

# @deco
# def add(a, b):
#     return a + b
#############################################














