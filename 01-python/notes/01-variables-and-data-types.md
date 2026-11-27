# Unit 01 — Variables and Data Types

- **객체 참조와 재대입** — 변수 이름은 객체를 참조한다. 두 이름이 같은 객체를 가리켜도 하나를 재대입하면 그 이름의 참조만 바뀐다.
- **기본 자료형과 변환** — `int`, `float`, `str`, `bool`, `NoneType`을 구분한다. 변환 결과를 다음 연산에 쓰려면 변수에 대입하거나 변환식을 직접 사용한다.
- **논리값과 비교** — `bool()`은 조건에서 참으로 평가되는지 알려 준다. `==`는 값의 동등성, `is`는 같은 객체인지 확인한다. 자료형이 다른 숫자도 값이 같을 수 있다.
- **부동소수점 오차** — 일부 십진 소수는 이진 부동소수점으로 근사된다. 계산 결과에 허용 오차가 있는 경우 `math.isclose()`로 비교한다.

## 참고 자료

- [객체, 값, 형](https://docs.python.org/ko/3.12/reference/datamodel.html)
- [내장형과 논리값 검사](https://docs.python.org/ko/3.12/library/stdtypes.html)
- [내장 함수](https://docs.python.org/ko/3.12/library/functions.html)
- [부동소수점 산술](https://docs.python.org/ko/3.12/tutorial/floatingpoint.html)
