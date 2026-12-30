# P02 — v0 분할·데이터 계보

Day 1 / NCS N2 / E02 / R01 4–5 / R03 8–13

50분: 문제·예측/개념/시연/실습/피드백 = 5/10/10/20/5분

## 학습 목표

같은 물체의 앞·뒷면은 독립 표본처럼 보일 수 있다. 파일 해시 일치만으로 제품 독립성을 증명할 수 없다.

## P02-S01 한 제품의 사진이 두 분할에 들어가면?

같은 물체의 앞·뒷면은 독립 표본처럼 보일 수 있다.

- 제품 A — 앞면 train / 뒷면 test

- 제품 B — 다른 제품 val

- 문제 — 제품 A의 특징을 이미 학습

예측: 한 제품의 사진이 두 분할에 들어가면?

## P02-S02 분할별 역할

핵심 개념과 검사 설계에서의 역할

- Train — 가중치 갱신

- Val — 모델·임계값 선택

- Test — 동결 후 독립 평가

같은 물체의 앞·뒷면은 독립 표본처럼 보일 수 있다.

## P02-S03 그룹 단위 분할 검사

교육용 개념 도식 및 예시. 실제 제조 모델 결과와 구분한다.

- 원본 — 파일과 그룹 ID

- Manifest — label/split/hash

- 검증 — 그룹·파일·해시 중복

- 승인 — 각 split에 OK/NG 존재

각 단계의 입력과 출력, 검증 조건을 구별한다.

## P02-S04 시연: v0 분할·데이터 계보

기존 코드의 설명용 발췌 또는 자체 예시 (단독 실행용 아님)

```python

manifest(write_csv(rows), root)
leak[-1]['group_id'] = leak[0]['group_id']
manifest(write_csv(leak), root)

```

- 첫 호출 정상

- 두 번째 호출 group leakage

- CPU 워크북의 변수 사용

실제 실행은 기존 검증된 워크북의 안내를 따른다.

## P02-S05 팀 실습: v0 분할·데이터 계보

20분 기본 활동 (2~3인 팀)

### 기본 학습·실습

1. CPU 워크북 Run all

2. manifest_rows와 group_leak 출력 확인

3. 그룹 교차의 이유를 E02에 기록

### 선택 심화

- 근접 중복은 해시만으로 발견되지 않음을 설명

- 물리 그룹 근거 제안

E02 제출. 가상·합성·실제 관측 및 실행 상태 구분.

## P02-S06 동일 그룹 교차는 거부

결과 해석과 제출물 확인

- 정상 — 6행

- 변경 — group leak REJECTED

- 실제 VisA — 물리 그룹 HOLD

파일 해시 일치만으로 제품 독립성을 증명할 수 없다.

## 실행 경로와 대체 운영

[CPU Colab](../../p07_lab/cpu_workshop_colab.ipynb)에서 Run all. 로컬 대체: 저장소 루트에서 `python docs/2027_vision_ai_24h/p07_lab/cpu_workshop.py`. 필요한 Pillow 환경은 기존 가이드 참고. GPU 미배정/실행 불가 시 기존 증거를 분석하고 신규 실행 NOT_RUN으로 기록.

## 제출과 검증

E02: 팀/개인 ID, 입력·예측·관측/미실행, 근거/해석, AI 사용 및 검증, 상태(PASS/FAIL/NOT_RUN/HOLD). 기본 완료 후 심화 선택, 미수행 감점 없음. 기존 실제 제조 학습·독립 평가 NOT_RUN, 원본/권리/그룹 HOLD, 공식 평가 HOLD, Windows 제외 NOT_RUN.

## 출처

- [P08_DAY1_LECTURE_KO.md](../../P08_DAY1_LECTURE_KO.md)

- [P04_SESSION_PLAN_KO.md](../../P04_SESSION_PLAN_KO.md)

- [P07_STUDENT_LAB_GUIDE_KO.md](../../P07_STUDENT_LAB_GUIDE_KO.md)

- [p07_lab/cpu_workshop.py](../../p07_lab/cpu_workshop.py)

- [p07_lab/cpu_workshop_colab.ipynb](../../p07_lab/cpu_workshop_colab.ipynb)

- [p05_lab/core.py](../../p05_lab/core.py)
