# P15 — v1 데이터 구축

Day 2 / NCS - / E15 / R01 30–31 / R03 86–91

50분: 문제·예측/개념/시연/실습/피드백 = 5/10/10/20/5분

## 학습 목표

평가 대상이 바뀌면 개선 전후의 동일 조건 비교가 무너진다. E15에 test 행·해시 고정 근거를 기록한다.

## P15-S01 test 라벨을 바꾼 뒤 점수가 올랐다면?

평가 대상이 바뀌면 개선 전후의 동일 조건 비교가 무너진다.

- v0 — 기준 데이터

- v1 — train/val 개선

- Test — 동일 행/해시

예측: test 라벨을 바꾼 뒤 점수가 올랐다면?

## P15-S02 v0/v1 데이터 계보

핵심 개념과 검사 설계에서의 역할

- Train — 변경 가능

- Val — 변경 가능

- Test — 불변

평가 대상이 바뀌면 개선 전후의 동일 조건 비교가 무너진다.

## P15-S03 고정 test 검증

교육용 개념 도식 및 예시. 실제 제조 모델 결과와 구분한다.

- v0 — manifest

- v1 — 변경표

- fixed_test — test 행 전체 대조

- 결과 — 차이 시 거부

각 단계의 입력과 출력, 검증 조건을 구별한다.

## P15-S04 시연: v1 데이터 구축

기존 코드의 설명용 발췌 또는 자체 예시 (단독 실행용 아님)

```python

fixed_test(approved, approved)
changed[-1]['label'] = 'OK'
fixed_test(approved, changed)

```

- CPU 워크북 변수 사용

- 동일 입력 통과

- 변경은 ValueError

실제 실행은 기존 검증된 워크북의 안내를 따른다.

## P15-S05 팀 실습: v1 데이터 구축

20분 기본 활동 (2~3인 팀)

### 기본 학습·실습

1. CPU 워크북 fixed_test 확인

2. changed_test 결과 기록

3. v0/v1 diff 표 제출

### 선택 심화

- 근접중복과 분포 변경 검토

- 새 holdout 준비 원칙

E15 제출. 가상·합성·실제 관측 및 실행 상태 구분.

## P15-S06 test 변경은 비교 실패

결과 해석과 제출물 확인

- 고정 test — PASS

- changed_test — REJECTED

- 실제 v1 — HOLD

E15에 test 행·해시 고정 근거를 기록한다.

## 실행 경로와 대체 운영

[CPU Colab](../../p07_lab/cpu_workshop_colab.ipynb)에서 Run all. 로컬 대체: 저장소 루트에서 `python docs/2027_vision_ai_24h/p07_lab/cpu_workshop.py`. 필요한 Pillow 환경은 기존 가이드 참고. GPU 미배정/실행 불가 시 기존 증거를 분석하고 신규 실행 NOT_RUN으로 기록.

## 제출과 검증

E15: 팀/개인 ID, 입력·예측·관측/미실행, 근거/해석, AI 사용 및 검증, 상태(PASS/FAIL/NOT_RUN/HOLD). 기본 완료 후 심화 선택, 미수행 감점 없음. 기존 실제 제조 학습·독립 평가 NOT_RUN, 원본/권리/그룹 HOLD, 공식 평가 HOLD, Windows 제외 NOT_RUN.

## 출처

- [P08_DAY2_LECTURE_KO.md](../../P08_DAY2_LECTURE_KO.md)

- [P04_SESSION_PLAN_KO.md](../../P04_SESSION_PLAN_KO.md)

- [P07_STUDENT_LAB_GUIDE_KO.md](../../P07_STUDENT_LAB_GUIDE_KO.md)

- [p07_lab/cpu_workshop.py](../../p07_lab/cpu_workshop.py)

- [p07_lab/cpu_workshop_colab.ipynb](../../p07_lab/cpu_workshop_colab.ipynb)

- [p05_lab/core.py](../../p05_lab/core.py)
