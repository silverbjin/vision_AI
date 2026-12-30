# P19 — 동일 test 모델 비교

Day 3 / NCS - / E19 / R01 38–39 / R03 110–115

50분: 문제·예측/개념/시연/실습/피드백 = 5/10/10/20/5분

## 학습 목표

비교 대상, 데이터, 판정 정책이 같은 경우만 의미가 있다. E19 실제 없는 모델은 성능 순위를 매기지 않는다.

## P19-S01 합성 모델과 제조 모델을 한 순위에 놓을까?

비교 대상, 데이터, 판정 정책이 같은 경우만 의미가 있다.

- S0/S1 — 합성

- M0/M1/M2 — 제조 계획

- 동일 test — 비교 전제

예측: 합성 모델과 제조 모델을 한 순위에 놓을까?

## P19-S02 기존 관측과 미실행 모델

핵심 개념과 검사 설계에서의 역할

- S0 — REVIEW 16/16

- S1 — REVIEW 16/16

- 제조 — 전부 NOT_RUN

비교 대상, 데이터, 판정 정책이 같은 경우만 의미가 있다.

## P19-S03 비교표의 필수 항목

교육용 개념 도식 및 예시. 실제 제조 모델 결과와 구분한다.

- 데이터 — test ID/hash

- 모델 — checkpoint

- 정책 — threshold

- 지표 — 분모·coverage

각 단계의 입력과 출력, 검증 조건을 구별한다.

## P19-S04 시연: 동일 test 모델 비교

기존 코드의 설명용 발췌 또는 자체 예시 (단독 실행용 아님)

```python

# 합성 관측, 자동 판정 없음
review, total = 16, 16
coverage = (total-review)/total
print(coverage)

```

- coverage = 0

- 자동 판정 precision N/A

- 실제 제조 지표 없음

실제 실행은 기존 검증된 워크북의 안내를 따른다.

## P19-S05 팀 실습: 동일 test 모델 비교

20분 기본 활동 (2~3인 팀)

### 기본 학습·실습

1. S0/S1 관측 표 작성

2. 제조 M0/M1/M2 값은 NOT_RUN

3. 비교 한계 설명

### 선택 심화

- REVIEW 비용 및 미검 비용

- 새로운 고정 holdout 설계

E19 제출. 가상·합성·실제 관측 및 실행 상태 구분.

## P19-S06 검사 유효성은 FAIL

결과 해석과 제출물 확인

- 합성 평가 실행 — PASS

- 자동 판정 coverage — 0 FAIL

- 제조 — NOT_RUN

E19 실제 없는 모델은 성능 순위를 매기지 않는다.

## 실행 경로와 대체 운영

수동 자료 분석·설계 활동. 명령 없음; 코드 조각은 설명용이며 실제 실행이 필요한 경우 기존 승인 실습 경로를 사용한다.

## 제출과 검증

E19: 팀/개인 ID, 입력·예측·관측/미실행, 근거/해석, AI 사용 및 검증, 상태(PASS/FAIL/NOT_RUN/HOLD). 기본 완료 후 심화 선택, 미수행 감점 없음. 기존 실제 제조 학습·독립 평가 NOT_RUN, 원본/권리/그룹 HOLD, 공식 평가 HOLD, Windows 제외 NOT_RUN.

## 출처

- [P08_DAY3_LECTURE_KO.md](../../P08_DAY3_LECTURE_KO.md)

- [P04_SESSION_PLAN_KO.md](../../P04_SESSION_PLAN_KO.md)

- [P07_STUDENT_LAB_GUIDE_KO.md](../../P07_STUDENT_LAB_GUIDE_KO.md)

- [P05_EXECUTION_EVIDENCE_KO.md](../../P05_EXECUTION_EVIDENCE_KO.md)

- [p05_lab/train.py](../../p05_lab/train.py)

- [p05_lab/student/synthetic_colab.ipynb](../../p05_lab/student/synthetic_colab.ipynb)
