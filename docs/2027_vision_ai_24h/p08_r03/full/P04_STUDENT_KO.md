# P04 — 전이학습과 초기 설정

Day 1 / NCS N3 / E04 / R01 8–9 / R03 20–25

50분: 문제·예측/개념/시연/실습/피드백 = 5/15/10/15/5분

## 학습 목표

소량 데이터에서 모든 파라미터를 처음부터 갱신할 필요는 없다. 설정값은 성능이나 학습시간 실측이 아니다.

## P04-S01 이미 학습된 특징을 재사용하는 이유

소량 데이터에서 모든 파라미터를 처음부터 갱신할 필요는 없다.

- 특징 — 일반 시각 패턴

- Head — 목표 클래스

- 조건 — 가중치 사용 권리 확인

예측: 이미 학습된 특징을 재사용하는 이유

## P04-S02 전이학습의 구성

핵심 개념과 검사 설계에서의 역할

- Backbone — 특징 추출

- Classifier — OK/NG logits

- 동결 — gradient 갱신 제한

소량 데이터에서 모든 파라미터를 처음부터 갱신할 필요는 없다.

## P04-S03 MobileNetV3-Small 초기화 흐름

교육용 개념 도식 및 예시. 실제 제조 모델 결과와 구분한다.

- weights=None — 구조 생성

- load — 승인 가중치

- classifier — 2개 클래스

- freeze — features 고정

각 단계의 입력과 출력, 검증 조건을 구별한다.

## P04-S04 시연: 전이학습과 초기 설정

기존 코드의 설명용 발췌 또는 자체 예시 (단독 실행용 아님)

```python

m.classifier[-1] = nn.Linear(
    m.classifier[-1].in_features, 2)
for p in m.features.parameters():
    p.requires_grad = False

```

- train.py 발췌

- 마지막 Linear 교체

- features.eval()도 적용

실제 실행은 기존 검증된 워크북의 안내를 따른다.

## P04-S05 팀 실습: 전이학습과 초기 설정

15분 기본 활동 (2~3인 팀)

### 기본 학습·실습

1. train.py를 읽고 초기화·동결 위치 표시

2. M0 LR/epoch/batch 표 작성

3. 승인 전 실행하지 않음

### 선택 심화

- 전체 backbone 학습의 비용

- BatchNorm 상태와 동결 차이

E04 제출. 가상·합성·실제 관측 및 실행 상태 구분.

## P04-S06 초기 설정 확인

결과 해석과 제출물 확인

- M0 — LR .001

- Batch — 32, epoch 5

- 상태 — 제조 NOT_RUN, 권리 HOLD

설정값은 성능이나 학습시간 실측이 아니다.

## 실행 경로와 대체 운영

수동 자료 분석·설계 활동. 명령 없음; 코드 조각은 설명용이며 실제 실행이 필요한 경우 기존 승인 실습 경로를 사용한다.

## 제출과 검증

E04: 팀/개인 ID, 입력·예측·관측/미실행, 근거/해석, AI 사용 및 검증, 상태(PASS/FAIL/NOT_RUN/HOLD). 기본 완료 후 심화 선택, 미수행 감점 없음. 기존 실제 제조 학습·독립 평가 NOT_RUN, 원본/권리/그룹 HOLD, 공식 평가 HOLD, Windows 제외 NOT_RUN.

## 출처

- [P08_DAY1_LECTURE_KO.md](../../P08_DAY1_LECTURE_KO.md)

- [P04_SESSION_PLAN_KO.md](../../P04_SESSION_PLAN_KO.md)

- [P07_STUDENT_LAB_GUIDE_KO.md](../../P07_STUDENT_LAB_GUIDE_KO.md)

- [P05_EXECUTION_EVIDENCE_KO.md](../../P05_EXECUTION_EVIDENCE_KO.md)

- [p05_lab/train.py](../../p05_lab/train.py)

- [p05_lab/student/synthetic_colab.ipynb](../../p05_lab/student/synthetic_colab.ipynb)
