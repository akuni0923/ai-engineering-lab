# DAY 01 — Final Assessment

## 1. Assessment Information

| Item | Description |
|---|---|
| Date | 2026-11-27 |
| Module | 01. Python Programming |
| Unit | 01. Variables and Data Types |
| Passing Score | 80/100 |
| Final Score | 70/100 |
| Status | Needs Review |

## 2. Assessment Results

| Category | Maximum Score | Actual Score |
|---|---:|---:|
| Conceptual Understanding | 20 | 15 |
| Code Prediction | 15 | 15 |
| Independent Implementation | 40 | 26 |
| Debugging | 25 | 14 |
| **Total** | **100** | **70** |

## 3. Mistake Analysis

### Q1. Conceptual Understanding

**Incorrect answer:**

변수란 변할 수 있는 수이다.

**Correct concept:**

Python에서 변수란 객체를 참조하기 위해 사용하는 이름이다.

**Additional mistake:**

int("2.5")가 오류를 발생시키는 이유를 단순히 문자열이기 때문이라고 설명하였다.

**Correction:**

"2.5"는 정수 형식의 문자열이 아니므로 ValueError가 발생한다.

### Q2. Code Prediction

- Score: 15/15
- 모든 출력 결과를 정확하게 예측하였다.

### Q3. Independent Implementation

**Completed:**

- 자료형 변환
- 두 모델의 정확도 계산
- 모델 성능 비교

**Incomplete:**

- 두 모델의 정확도 차이 계산
- 결과 출력
- 전체 프로그램 완성 및 실행

**Correction:**

difference = accuracy_b - accuracy_a

계산된 변수를 활용하여 모델 이름과 정확도, 정확도 차이 및 비교 결과를 출력해야 한다.

### Q4. Debugging

**Incorrect code:**

print(str(accuracy) + "%")

**Actual output:**

0.95%

**Expected output:**

95.0%

**Corrected code:**

accuracy_percent = accuracy * 100

print(str(accuracy_percent) + "%")

**Root cause:**

정확도의 비율과 백분율을 구분하지 않고 문자열로 변환하였다. 최초 답안에서는 오류 원인에 대한 설명도 누락하였다.

## 4. Supplementary Assessment

| Topic | Result |
|---|---|
| Definition of Variables | Pass |
| Independent Implementation | Needs Review |
| Percentage Conversion | Pass |

보충 평가에서 변수의 정의와 백분율 변환 오류를 수정하였다. 모델 정확도 비교 프로그램의 독립 구현은 해결하지 못하였다.

최초 독립 평가 점수는 70점으로 유지한다.

## 5. Review Plan

- [ ] 변수 간 연산 복습
- [ ] Truthy와 Falsy 복습
- [ ] None, 0, False의 차이 복습
- [ ] 모델 정확도 비교 프로그램 독립 재구현
- [ ] 요구 사항에 맞는 출력 코드 작성
- [ ] 오류 발생 원인을 자신의 언어로 설명

## 6. Reassessment

- Date: TBD
- Score: TBD
- Status: Pending