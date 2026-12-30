# P17 — 혼동행렬·coverage

Day 3 / NCS - / E17 / R01 34–35 / R03 98–103

50분: 문제·예측/개념/시연/실습/피드백 = 5/15/10/15/5분

## 학습 목표

가상 제조 사례: 불량을 정상으로 통과시키는 오류와 정상 제품을 거부하는 오류의 비용은 다를 수 있다. 기존 P05 합성 coverage 0: 자동 판정 precision/recall/F1은 N/A.

## P17-S01 정확도가 높으면 검사를 믿어도 될까?

가상 제조 사례: 불량을 정상으로 통과시키는 오류와 정상 제품을 거부하는 오류의 비용은 다를 수 있다.

- 오검 FP — 정상인데 NG — 불필요한 배제

- 미검 FN — 불량인데 OK — 불량 유출 가능성

- 보류/오류 — REVIEW / ERROR — 사람 확인 / 장애 처리

NG를 positive로 고정한다. 전체 검사 건수와 자동 판정 건수를 구분.

## P17-S02 혼동행렬: 자동 판정 4건

P07 가상 fixture 6건 가운데 OK/NG 자동 판정 4건만 사용

REVIEW 1건과 ERROR 1건은 행렬 밖에서 별도 집계한다.

## P17-S03 지표의 분모가 서로 다르다

P07 가상 fixture: TP=TN=FP=FN=1, REVIEW=1, ERROR=1

- Precision — TP / (TP + FP) = 1/2 = 50%

- Recall — TP / (TP + FN) = 1/2 = 50%

- F1 — 2TP / (2TP + FP + FN) = 2/4 = 50%

- Coverage — 자동 판정 / 전체 = 4/6 ≈ 66.7%

Precision/Recall/F1은 자동 판정 조건부. 분모가 0이면 N/A.

## P17-S04 시연: 판정쌍에서 지표 계산

P07 CPU 워크북의 가상 정답/판정쌍 및 P05 core.metrics

```python

pairs = [('OK','OK'), ('NG','NG'),
         ('OK','NG'), ('NG','OK'),
         ('NG','REVIEW'), ('OK','ERROR')]
m = metrics(pairs)
print(m['coverage'], m['precision'])

```

- 각 튜플: (정답, 판정)

- 기존 워크북에서 metrics import

- 기대: 4/6, 0.5 (가상 fixture)

실제 제조 이미지 추론 지표가 아니다.

## P17-S05 팀 실습: 숫자와 분모 검증

15분 기본 활동: 기존 CPU 워크북 재사용

### 기본 학습·실습

1. cpu_workshop_colab.ipynb Run all

2. 6개의 판정쌍으로 혼동행렬 수동 계산

3. 출력과 수동 계산 비교, 보류/오류 별도 기록

### 선택 심화

- 가상 판정쌍에서 REVIEW를 늘려 보기

- coverage 저하와 조건부 지표 관계 설명

E17 혼동행렬·지표·전체/자동 판정 분모·해석 제출

## P17-S06 지표 보고 시 반드시 확인할 항목

실제 검사 성능은 모델·임계값·고정 test의 실행 증거가 필요하다.

- 분모 — 자동 판정 조건부인지, 전체 기준인지

- 실패 — REVIEW/ERROR를 누락하지 않았는지

- 해석 — 가상·합성·실제 관측을 구별했는지

기존 P05 합성 coverage 0: 자동 판정 precision/recall/F1은 N/A.

## 실행 경로와 대체 운영

[CPU Colab](../../p07_lab/cpu_workshop_colab.ipynb)에서 Run all. 로컬 대체: 저장소 루트에서 `python docs/2027_vision_ai_24h/p07_lab/cpu_workshop.py`. 필요한 Pillow 환경은 기존 가이드 참고. GPU 미배정/실행 불가 시 기존 증거를 분석하고 신규 실행 NOT_RUN으로 기록.

## 제출과 검증

E17: 팀/개인 ID, 입력·예측·관측/미실행, 근거/해석, AI 사용 및 검증, 상태(PASS/FAIL/NOT_RUN/HOLD). 기본 완료 후 심화 선택, 미수행 감점 없음. 기존 실제 제조 학습·독립 평가 NOT_RUN, 원본/권리/그룹 HOLD, 공식 평가 HOLD, Windows 제외 NOT_RUN.

## 출처

- [P08_DAY3_LECTURE_KO.md](../../P08_DAY3_LECTURE_KO.md)

- [P04_SESSION_PLAN_KO.md](../../P04_SESSION_PLAN_KO.md)

- [P07_STUDENT_LAB_GUIDE_KO.md](../../P07_STUDENT_LAB_GUIDE_KO.md)

- [p07_lab/cpu_workshop.py](../../p07_lab/cpu_workshop.py)

- [p07_lab/cpu_workshop_colab.ipynb](../../p07_lab/cpu_workshop_colab.ipynb)

- [p05_lab/core.py](../../p05_lab/core.py)
