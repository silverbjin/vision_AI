# P08 — 재학습 준비·체크포인트

Day 1 / NCS N4 / E08 / R01 16–17 / R03 44–49

50분: 문제·예측/개념/시연/실습/피드백 = 5/10/10/20/5분

## 학습 목표

같은 파일명이라도 모델 바이트와 학습 조건이 달라질 수 있다. E08 경로·계보·실행 계획. 가상의 해시를 만들지 않는다.

## P08-S01 체크포인트 이름이 같으면 같은 모델인가?

같은 파일명이라도 모델 바이트와 학습 조건이 달라질 수 있다.

- 상태 — state_dict

- 식별 — SHA256

- 재현 — 구성·데이터·seed

예측: 체크포인트 이름이 같으면 같은 모델인가?

## P08-S02 체크포인트 계보

핵심 개념과 검사 설계에서의 역할

- Initial — 공유 초기 상태

- M0/M1 — 독립 학습 결과

- Frozen — 선택·임계값 기록

같은 파일명이라도 모델 바이트와 학습 조건이 달라질 수 있다.

## P08-S03 재현 가능한 기록

교육용 개념 도식 및 예시. 실제 제조 모델 결과와 구분한다.

- Manifest — v0 hash

- Initial — 초기 hash

- Checkpoint — 모델 hash

- Frozen — val 선택 저장

각 단계의 입력과 출력, 검증 조건을 구별한다.

## P08-S04 시연: 재학습 준비·체크포인트

기존 코드의 설명용 발췌 또는 자체 예시 (단독 실행용 아님)

```python

# train.py의 구조 발췌
initial = out / 'initial.pt'
m.load_state_dict(torch.load(
    initial, weights_only=True))
ck = out / (name + '.pt')

```

- 초기 state 공유

- 실행별 결과 분리

- 권리 승인 전 실행 금지

실제 실행은 기존 검증된 워크북의 안내를 따른다.

## P08-S05 팀 실습: 재학습 준비·체크포인트

20분 기본 활동 (2~3인 팀)

### 기본 학습·실습

1. train.py에서 initial/ck/frozen 경로 표시

2. 필요한 메타데이터 목록 작성

3. 미실행 상태 기록

### 선택 심화

- 중단 재개와 독립 초기화의 구분

- optimizer 상태 필요성

E08 제출. 가상·합성·실제 관측 및 실행 상태 구분.

## P08-S06 파일 존재와 증거의 차이

결과 해석과 제출물 확인

- 경로 — 계획

- 해시 — 실제 파일 존재 시

- 제조 checkpoint — NOT_RUN

E08 경로·계보·실행 계획. 가상의 해시를 만들지 않는다.

## 실행 경로와 대체 운영

수동 자료 분석·설계 활동. 명령 없음; 코드 조각은 설명용이며 실제 실행이 필요한 경우 기존 승인 실습 경로를 사용한다.

## 제출과 검증

E08: 팀/개인 ID, 입력·예측·관측/미실행, 근거/해석, AI 사용 및 검증, 상태(PASS/FAIL/NOT_RUN/HOLD). 기본 완료 후 심화 선택, 미수행 감점 없음. 기존 실제 제조 학습·독립 평가 NOT_RUN, 원본/권리/그룹 HOLD, 공식 평가 HOLD, Windows 제외 NOT_RUN.

## 출처

- [P08_DAY1_LECTURE_KO.md](../../P08_DAY1_LECTURE_KO.md)

- [P04_SESSION_PLAN_KO.md](../../P04_SESSION_PLAN_KO.md)

- [P07_STUDENT_LAB_GUIDE_KO.md](../../P07_STUDENT_LAB_GUIDE_KO.md)

- [P05_EXECUTION_EVIDENCE_KO.md](../../P05_EXECUTION_EVIDENCE_KO.md)

- [p05_lab/train.py](../../p05_lab/train.py)

- [p05_lab/student/synthetic_colab.ipynb](../../p05_lab/student/synthetic_colab.ipynb)
