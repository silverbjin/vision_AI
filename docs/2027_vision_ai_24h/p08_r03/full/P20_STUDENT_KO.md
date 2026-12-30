# P20 — 객체탐지 비교 미니

Day 3 / NCS - / E20 / R01 40–41 / R03 116–121

50분: 문제·예측/개념/시연/실습/피드백 = 5/10/15/15/5분

## 학습 목표

탐지 점수와 제품의 합격 구성 규칙은 별개다. BOLTS/YOLO11s 실제 학습 NOT_RUN/HOLD. E20 가상 출력 제출.

## P20-S01 부품을 모두 탐지했으면 OK인가?

탐지 점수와 제품의 합격 구성 규칙은 별개다.

- 분류 — 이미지 점수

- 탐지 — bbox/class/score

- 규칙 — 요구 수량

예측: 부품을 모두 탐지했으면 OK인가?

## P20-S02 가상 부품 검사의 출력

핵심 개념과 검사 설계에서의 역할

- Bolt — 1개 필요

- Nut — 1개 필요

- 기준 — class별 정확한 수량

탐지 점수와 제품의 합격 구성 규칙은 별개다.

## P20-S03 탐지에서 제품 판정까지

교육용 개념 도식 및 예시. 실제 제조 모델 결과와 구분한다.

- BBox — 위치와 클래스

- Filter — 점수 기준

- Count — 클래스 집계

- Rule — 요구 수량 비교

각 단계의 입력과 출력, 검증 조건을 구별한다.

## P20-S04 시연: 객체탐지 비교 미니

기존 코드의 설명용 발췌 또는 자체 예시 (단독 실행용 아님)

```python

required = {'Bolt': 1, 'Nut': 1}
status, counts = bbox_rule(
    detections, required)
print(status, counts)

```

- CPU fixture detections 사용

- 정상/누락/중복 비교

- YOLO 추론 아님

실제 실행은 기존 검증된 워크북의 안내를 따른다.

## P20-S05 팀 실습: 객체탐지 비교 미니

15분 기본 활동 (2~3인 팀)

### 기본 학습·실습

1. CPU 워크북 bbox 출력 확인

2. 중복·누락 결과 설명

3. 점수 미달 가상 사례 추가 설계

### 선택 심화

- NMS는 겹침 후보를 억제하는 방법

- 실제 중복 제거 정책 한계

E20 제출. 가상·합성·실제 관측 및 실행 상태 구분.

## P20-S06 탐지 모형과 검사 규칙

결과 해석과 제출물 확인

- 정상 수량 — OK

- 누락/중복 — NG

- 잘못된 bbox — ERROR

BOLTS/YOLO11s 실제 학습 NOT_RUN/HOLD. E20 가상 출력 제출.

## 실행 경로와 대체 운영

[CPU Colab](../../p07_lab/cpu_workshop_colab.ipynb)에서 Run all. 로컬 대체: 저장소 루트에서 `python docs/2027_vision_ai_24h/p07_lab/cpu_workshop.py`. 필요한 Pillow 환경은 기존 가이드 참고. GPU 미배정/실행 불가 시 기존 증거를 분석하고 신규 실행 NOT_RUN으로 기록.

## 제출과 검증

E20: 팀/개인 ID, 입력·예측·관측/미실행, 근거/해석, AI 사용 및 검증, 상태(PASS/FAIL/NOT_RUN/HOLD). 기본 완료 후 심화 선택, 미수행 감점 없음. 기존 실제 제조 학습·독립 평가 NOT_RUN, 원본/권리/그룹 HOLD, 공식 평가 HOLD, Windows 제외 NOT_RUN.

## 출처

- [P08_DAY3_LECTURE_KO.md](../../P08_DAY3_LECTURE_KO.md)

- [P04_SESSION_PLAN_KO.md](../../P04_SESSION_PLAN_KO.md)

- [P07_STUDENT_LAB_GUIDE_KO.md](../../P07_STUDENT_LAB_GUIDE_KO.md)

- [p07_lab/cpu_workshop.py](../../p07_lab/cpu_workshop.py)

- [p07_lab/cpu_workshop_colab.ipynb](../../p07_lab/cpu_workshop_colab.ipynb)

- [p05_lab/core.py](../../p05_lab/core.py)
