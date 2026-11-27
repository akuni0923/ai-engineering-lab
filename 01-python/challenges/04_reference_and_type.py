# Exercise 04. Reference & Type Challenge
# Topic: Object References, Type Conversion, and Equality

a = "100"
b = a

a = int(a)
c = a

a = a + 50
b = float(b)

print(a, type(a))
print(b, type(b))
print(c, type(c))
print(a == b)
print(b == c)
print(bool(c))


# Expected Output
# 150 <class 'int'>
# 100.0 <class 'float'>
# 100 <class 'int'>
# False
# True
# True


# Mistake Analysis
# Initial prediction: b == c → False
# Correct result: b == c → True
#
# int와 float는 자료형이 다르더라도
# 숫자 값이 같으면 == 비교 결과는 True이다.


# Key Takeaways
# 1. 변수는 객체를 참조하는 이름이다.
# 2. 재대입은 기존 객체가 아닌 변수의 참조를 변경한다.
# 3. 자료형이 다르더라도 값이 같을 수 있다.
# 4. bool()을 통한 논리값 평가와 == 비교는 다르다.
#
# a에 50을 더해 재대입하더라도
# c는 기존 정수 객체 100을 계속 참조한다.