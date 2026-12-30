# P09 — M1 비교

Day 2 / NCS N4 / E09 / R01 18–19 / R03 50–55

50분: 문제·예측/개념/시연/실습/피드백 = 5/10/5/25/5분

## 학습 목표

측정 조건과 검사 성능을 같이 비교해야 한다. E09에 관측·조건과 한계를 명시한다.

## P09-S01 M1의 학습 시간이 짧으면 더 좋은가?

측정 조건과 검사 성능을 같이 비교해야 한다.

- 시간 — 실행 구간

- Val — 선택용 지표

- Test — 동결 후 평가

예측: M1의 학습 시간이 짧으면 더 좋은가?

## P09-S02 기존 합성 관측 비교

핵심 개념과 검사 설계에서의 역할

- S0 — LR .001 / 2.209초

- S1 — LR .0003 / .580초

- 공통 — val accuracy .5

측정 조건과 검사 성능을 같이 비교해야 한다.

## P09-S03 비교의 통제 조건

교육용 개념 도식 및 예시. 실제 제조 모델 결과와 구분한다.

- 동일 초기화 — seed/weight

- 동일 입력 — v0 또는 합성

- 단일 변경 — LR

- 해석 — 시간과 지표

각 단계의 입력과 출력, 검증 조건을 구별한다.

## P09-S04 시연: M1 비교

기존 코드의 설명용 발췌 또는 자체 예시 (단독 실행용 아님)

```python

# 기존 P05 관측 전사
s0, s1 = 2.209, .580
print(s0, s1)
# 시간은 합성 실행 관측값

```

- 제조 M0/M1 아님

- 단일 측정값

- GPU 워밍업 영향 미검증

실제 실행은 기존 검증된 워크북의 안내를 따른다.

## P09-S05 팀 실습: M1 비교

25분 기본 활동 (2~3인 팀)

### 기본 학습·실습

1. 기존 로그 또는 GPU 가능 시 합성 notebook 확인

2. LR·시간·val·hash 비교

3. 미실행을 표시

### 선택 심화

- 반복 측정·워밍업 통제안

- 시간과 품질 별도 비교

E09 제출. 가상·합성·실제 관측 및 실행 상태 구분.

## P09-S06 제조 M1 비교는 미실행

결과 해석과 제출물 확인

- S0/S1 — 학습 실행 PASS

- 자동 검사 — coverage 0 FAIL

- M0/M1 — NOT_RUN

E09에 관측·조건과 한계를 명시한다.

## 실행 경로와 대체 운영

[합성 Colab](../../p05_lab/student/synthetic_colab.ipynb)에서 승인된 무료 GPU가 있을 때만 Run all. 배정 실패 시 기존 합성 관측을 분석. 제조 실제 학습은 승인 전 금지.

## 제출과 검증

E09: 팀/개인 ID, 입력·예측·관측/미실행, 근거/해석, AI 사용 및 검증, 상태(PASS/FAIL/NOT_RUN/HOLD). 기본 완료 후 심화 선택, 미수행 감점 없음. 기존 실제 제조 학습·독립 평가 NOT_RUN, 원본/권리/그룹 HOLD, 공식 평가 HOLD, Windows 제외 NOT_RUN.

## 출처

- [P08_DAY2_LECTURE_KO.md](../../P08_DAY2_LECTURE_KO.md)

- [P04_SESSION_PLAN_KO.md](../../P04_SESSION_PLAN_KO.md)

- [P07_STUDENT_LAB_GUIDE_KO.md](../../P07_STUDENT_LAB_GUIDE_KO.md)

- [P05_EXECUTION_EVIDENCE_KO.md](../../P05_EXECUTION_EVIDENCE_KO.md)

- [p05_lab/train.py](../../p05_lab/train.py)

- [p05_lab/student/synthetic_colab.ipynb](../../p05_lab/student/synthetic_colab.ipynb)
