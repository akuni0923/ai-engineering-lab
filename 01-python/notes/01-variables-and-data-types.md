# Unit 01. Variables and Data Types

## 1. Variables and Objects

Python에서 변수는 객체를 참조하는 이름이다.

- Assignment: 변수 이름을 객체에 연결하는 것
- Reassignment: 변수 이름이 다른 객체를 참조하도록 변경하는 것
- Dynamic Typing: 변수에 특정 자료형이 고정되지 않는 특성

## 2. Built-in Data Types

| Type | Description | Example |
|---|---|---|
| int | 정수 | 100 |
| float | 부동소수점 수 | 0.001 |
| str | 문자열 | "Python" |
| bool | 논리형 | True |
| NoneType | 값의 부재 | None |
| list | 리스트 | [1, 2, 3] |
| tuple | 튜플 | (1, 2, 3) |
| dict | 딕셔너리 | {"epoch": 100} |
| set | 집합 | {1, 2, 3} |
| complex | 복소수 | 2 + 3j |

## 3. Type Conversion

- int(): 정수 변환
- float(): 부동소수점 수 변환
- str(): 문자열 변환
- bool(): 논리값 변환
- type(): 객체의 자료형 반환

자료형 변환 결과를 재대입하지 않으면 기존 변수의 참조는 변경되지 않는다.

## 4. Truthy and Falsy

대표적인 Falsy 값:

- False
- None
- 0, 0.0
- 빈 문자열
- 빈 리스트, 튜플, 딕셔너리, 집합

비어 있지 않은 문자열은 내용과 관계없이 True로 평가된다.

## 5. Equality and Identity

- `==`: 값의 동등성 비교
- `is`: 객체의 동일성 비교
- `type()`: 객체의 자료형 확인

숫자 값이 같다면 int와 float의 비교 결과는 True가 될 수 있다.

None은 논리적으로 False로 평가되지만 False와 동일한 값은 아니다.

## 6. Floating-point Error

일부 십진 소수는 이진 부동소수점 방식으로 정확하게 표현할 수 없다. 따라서 계산 과정에서 작은 오차가 발생할 수 있다.

실수의 근사 비교에는 math.isclose()를 활용할 수 있다.

## 7. Common Mistakes

| Incorrect | Correct |
|---|---|
| type.variable | type(variable) |
| int("3.14") | int(float("3.14")) |
| int(value)만 호출하여 기존 변수 변경 기대 | value = int(value) |
| 정확도 비율을 90과 비교 | 비율은 0.9와 비교 |
| bool("False")가 False라고 판단 | True |
| None == False | False |

## 8. Programming Principles

- 하드코딩을 피하고 입력값을 기반으로 결과를 계산한다.
- 입력, 처리, 출력의 순서로 문제를 분석한다.
- 비율과 백분율을 구분한다.
- 요구 사항을 빠짐없이 확인한다.
- 코드 작성 후 직접 실행하여 검증한다.

## References

- https://docs.python.org/ko/3.12/library/stdtypes.html
- https://docs.python.org/ko/3.12/library/functions.html
- https://docs.python.org/ko/3.12/tutorial/floatingpoint.html
- https://docs.python.org/ko/3.12/reference/datamodel.html