# P06 — 곡선 해석과 일반화

Day 1 / NCS N4 / E06 / R01 12–13 / R03 32–37

50분: 문제·예측/개념/시연/실습/피드백 = 5/10/10/20/5분

## 학습 목표

학습용 데이터에 맞춘 결과가 독립 데이터의 성능을 보장하지 않는다. 분포·라벨·설정을 추가 확인하기 전 원인을 단정하지 않는다.

## P06-S01 손실이 줄어도 일반화가 나쁠 수 있다

학습용 데이터에 맞춘 결과가 독립 데이터의 성능을 보장하지 않는다.

- Train loss — 적합도

- Val accuracy — 검증 분포

- Test — 아직 격리

예측: 손실이 줄어도 일반화가 나쁠 수 있다

## P06-S02 곡선이 보여주는 정보

핵심 개념과 검사 설계에서의 역할

- Train loss — 손실 추세

- Val metric — 별도 검증

- 과적합 — 가능한 가설

학습용 데이터에 맞춘 결과가 독립 데이터의 성능을 보장하지 않는다.

## P06-S03 가상 곡선 해석

교육용 개념 도식 및 예시. 실제 제조 모델 결과와 구분한다.

- Epoch 1 — loss .8 / val .6

- Epoch 2 — loss .5 / val .7

- Epoch 3 — loss .3 / val .6

- Epoch 4 — loss .2 / val .5

각 단계의 입력과 출력, 검증 조건을 구별한다.

## P06-S04 시연: 곡선 해석과 일반화

기존 코드의 설명용 발췌 또는 자체 예시 (단독 실행용 아님)

```python

# 가상 수치, 실제 학습 로그 아님
loss = [.8, .5, .3, .2]
val = [.6, .7, .6, .5]
print(max(val))

```

- 손실 감소

- val 최대 .7

- 실제 S0/S1 val accuracy .5

실제 실행은 기존 검증된 워크북의 안내를 따른다.

## P06-S05 팀 실습: 곡선 해석과 일반화

20분 기본 활동 (2~3인 팀)

### 기본 학습·실습

1. 가상 곡선 또는 기존 S0/S1 로그 비교

2. 관측값과 원인 가설 분리

3. coverage 0의 의미 설명

### 선택 심화

- 클래스 불균형 검토

- seed와 분포의 영향 가설

E06 제출. 가상·합성·실제 관측 및 실행 상태 구분.

## P06-S06 학습 성공과 검사 유효성 구분

결과 해석과 제출물 확인

- 관측 — S0/S1 val .5

- 자동 판정 — 0/16 각각

- 결론 — 검사 유효성 FAIL

분포·라벨·설정을 추가 확인하기 전 원인을 단정하지 않는다.

## 실행 경로와 대체 운영

수동 자료 분석·설계 활동. 명령 없음; 코드 조각은 설명용이며 실제 실행이 필요한 경우 기존 승인 실습 경로를 사용한다.

## 제출과 검증

E06: 팀/개인 ID, 입력·예측·관측/미실행, 근거/해석, AI 사용 및 검증, 상태(PASS/FAIL/NOT_RUN/HOLD). 기본 완료 후 심화 선택, 미수행 감점 없음. 기존 실제 제조 학습·독립 평가 NOT_RUN, 원본/권리/그룹 HOLD, 공식 평가 HOLD, Windows 제외 NOT_RUN.

## 출처

- [P08_DAY1_LECTURE_KO.md](../../P08_DAY1_LECTURE_KO.md)

- [P04_SESSION_PLAN_KO.md](../../P04_SESSION_PLAN_KO.md)

- [P07_STUDENT_LAB_GUIDE_KO.md](../../P07_STUDENT_LAB_GUIDE_KO.md)

- [P05_EXECUTION_EVIDENCE_KO.md](../../P05_EXECUTION_EVIDENCE_KO.md)

- [p05_lab/train.py](../../p05_lab/train.py)

- [p05_lab/student/synthetic_colab.ipynb](../../p05_lab/student/synthetic_colab.ipynb)
