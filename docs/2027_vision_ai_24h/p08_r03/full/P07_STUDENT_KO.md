# P07 — 단일 인자 조율

Day 1 / NCS N3 / E07 / R01 14–15 / R03 38–43

50분: 문제·예측/개념/시연/실습/피드백 = 5/15/10/15/5분

## 학습 목표

LR과 batch를 동시에 변경하면 효과를 분리하기 어렵다. LR 변경이 개선을 보장하지 않으며 실제 M0/M1 NOT_RUN.

## P07-S01 두 설정을 동시에 바꾸면?

LR과 batch를 동시에 변경하면 효과를 분리하기 어렵다.

- LR — 갱신 크기

- Batch — 표본 묶음

- Epoch — 전체 순회

예측: 두 설정을 동시에 바꾸면?

## P07-S02 M0/M1 통제변수

핵심 개념과 검사 설계에서의 역할

- M0 — LR .001

- M1 — LR .0003

- 고정 — v0, 초기 상태, seed, batch, epoch

LR과 batch를 동시에 변경하면 효과를 분리하기 어렵다.

## P07-S03 독립 비교의 순서

교육용 개념 도식 및 예시. 실제 제조 모델 결과와 구분한다.

- 초기 상태 — 동일 hash

- M0 — LR .001

- M1 — LR .0003

- 평가 — 동일 val 정책

각 단계의 입력과 출력, 검증 조건을 구별한다.

## P07-S04 시연: 단일 인자 조율

기존 코드의 설명용 발췌 또는 자체 예시 (단독 실행용 아님)

```python

m0 = {'lr': .001, 'batch': 32}
m1 = {'lr': .0003, 'batch': 32}
print([k for k in m0
       if m0[k] != m1[k]])

```

- 가상 설정 비교

- 예상 ['lr']

- 데이터와 seed도 실제 비교 시 확인

실제 실행은 기존 검증된 워크북의 안내를 따른다.

## P07-S05 팀 실습: 단일 인자 조율

15분 기본 활동 (2~3인 팀)

### 기본 학습·실습

1. M0/M1 설계 diff 작성

2. 통제 변수와 비교 지표 표시

3. 기대 결과 대신 가설 기록

### 선택 심화

- batch만 변경하는 별도 실험

- 예산과 반복 설계

E07 제출. 가상·합성·실제 관측 및 실행 상태 구분.

## P07-S06 변경 인자는 하나

결과 해석과 제출물 확인

- 비교 — LR만 변경

- 관측 — 실제 제조 미실행

- 제출 — E07 diff와 가설

LR 변경이 개선을 보장하지 않으며 실제 M0/M1 NOT_RUN.

## 실행 경로와 대체 운영

수동 자료 분석·설계 활동. 명령 없음; 코드 조각은 설명용이며 실제 실행이 필요한 경우 기존 승인 실습 경로를 사용한다.

## 제출과 검증

E07: 팀/개인 ID, 입력·예측·관측/미실행, 근거/해석, AI 사용 및 검증, 상태(PASS/FAIL/NOT_RUN/HOLD). 기본 완료 후 심화 선택, 미수행 감점 없음. 기존 실제 제조 학습·독립 평가 NOT_RUN, 원본/권리/그룹 HOLD, 공식 평가 HOLD, Windows 제외 NOT_RUN.

## 출처

- [P08_DAY1_LECTURE_KO.md](../../P08_DAY1_LECTURE_KO.md)

- [P04_SESSION_PLAN_KO.md](../../P04_SESSION_PLAN_KO.md)

- [P07_STUDENT_LAB_GUIDE_KO.md](../../P07_STUDENT_LAB_GUIDE_KO.md)

- [P05_EXECUTION_EVIDENCE_KO.md](../../P05_EXECUTION_EVIDENCE_KO.md)

- [p05_lab/train.py](../../p05_lab/train.py)

- [p05_lab/student/synthetic_colab.ipynb](../../p05_lab/student/synthetic_colab.ipynb)
