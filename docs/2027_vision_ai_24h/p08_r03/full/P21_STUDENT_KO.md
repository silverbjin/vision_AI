# P21 — 공통 검사 엔진

Day 3 / NCS - / E21 / R01 42–43 / R03 122–127

50분: 문제·예측/개념/시연/실습/피드백 = 5/10/10/20/5분

## 학습 목표

예외를 합격으로 처리하면 오류가 제품 판정으로 전파된다. E21 입력·가상 점수·판정 및 오류 경로 제출.

## P21-S01 파일 읽기에 실패했는데 OK를 반환하면?

예외를 합격으로 처리하면 오류가 제품 판정으로 전파된다.

- 입력 — 파일

- 모델 — 점수

- 정책 — 판정 또는 ERROR

예측: 파일 읽기에 실패했는데 OK를 반환하면?

## P21-S02 공통 판정 규칙

핵심 개념과 검사 설계에서의 역할

- p < lo — OK

- lo ≤ p < hi — REVIEW

- p ≥ hi — NG

예외를 합격으로 처리하면 오류가 제품 판정으로 전파된다.

## P21-S03 검사 엔진의 흐름

교육용 개념 도식 및 예시. 실제 제조 모델 결과와 구분한다.

- Decode — 파일→RGB

- Predict — NG 점수

- Decision — threshold

- Log — 상태와 오류

각 단계의 입력과 출력, 검증 조건을 구별한다.

## P21-S04 시연: 공통 검사 엔진

기존 코드의 설명용 발췌 또는 자체 예시 (단독 실행용 아님)

```python

# 자체 가상 점수 함수
r = inspect_file(path, lambda _: .5,
                 .4, .6)
print(r['decision'])

```

- CPU fixture path

- .5는 가상 점수

- REVIEW 예상

실제 실행은 기존 검증된 워크북의 안내를 따른다.

## P21-S05 팀 실습: 공통 검사 엔진

20분 기본 활동 (2~3인 팀)

### 기본 학습·실습

1. CPU 워크북 file/boundaries 출력 확인

2. missing/corrupt ERROR 기록

3. 실제 모델 구분

### 선택 심화

- NaN·범위 밖 점수

- 임계값 경계의 회귀 테스트

E21 제출. 가상·합성·실제 관측 및 실행 상태 구분.

## P21-S06 오류를 별도로 처리

결과 해석과 제출물 확인

- 정상 mock — OK/REVIEW/NG

- 누락·손상 — ERROR

- 실제 추론 — NOT_RUN

E21 입력·가상 점수·판정 및 오류 경로 제출.

## 실행 경로와 대체 운영

[CPU Colab](../../p07_lab/cpu_workshop_colab.ipynb)에서 Run all. 로컬 대체: 저장소 루트에서 `python docs/2027_vision_ai_24h/p07_lab/cpu_workshop.py`. 필요한 Pillow 환경은 기존 가이드 참고. GPU 미배정/실행 불가 시 기존 증거를 분석하고 신규 실행 NOT_RUN으로 기록.

## 제출과 검증

E21: 팀/개인 ID, 입력·예측·관측/미실행, 근거/해석, AI 사용 및 검증, 상태(PASS/FAIL/NOT_RUN/HOLD). 기본 완료 후 심화 선택, 미수행 감점 없음. 기존 실제 제조 학습·독립 평가 NOT_RUN, 원본/권리/그룹 HOLD, 공식 평가 HOLD, Windows 제외 NOT_RUN.

## 출처

- [P08_DAY3_LECTURE_KO.md](../../P08_DAY3_LECTURE_KO.md)

- [P04_SESSION_PLAN_KO.md](../../P04_SESSION_PLAN_KO.md)

- [P07_STUDENT_LAB_GUIDE_KO.md](../../P07_STUDENT_LAB_GUIDE_KO.md)

- [p07_lab/cpu_workshop.py](../../p07_lab/cpu_workshop.py)

- [p07_lab/cpu_workshop_colab.ipynb](../../p07_lab/cpu_workshop_colab.ipynb)

- [p05_lab/core.py](../../p05_lab/core.py)
