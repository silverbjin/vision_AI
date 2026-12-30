# P10 — 선택·저장 및 W01

Day 2 / NCS N4 / E10 / R01 20–21 / R03 56–61

50분: 문제·예측/개념/시연/실습/피드백 = 5/5/5/10/5분 + 일반 복습 20분(공식 W01/W02 HOLD)

## 학습 목표

test 결과가 모델 선택에 영향을 주면 독립 평가가 약해진다. 개인 서술형 공식 시험에 AI 금지. 현재 공식 문항·정답 없음.

## P10-S01 독립 test로 임계값을 고르면?

test 결과가 모델 선택에 영향을 주면 독립 평가가 약해진다.

- Val — 선택 기준

- Frozen — 모델/정책

- Test — 마지막 평가

예측: 독립 test로 임계값을 고르면?

## P10-S02 선택과 동결

핵심 개념과 검사 설계에서의 역할

- Checkpoint — val 기준

- Threshold — val에서 결정

- Frozen — test 전 기록

test 결과가 모델 선택에 영향을 주면 독립 평가가 약해진다.

## P10-S03 독립 평가 절차

교육용 개념 도식 및 예시. 실제 제조 모델 결과와 구분한다.

- Val — 모델 후보 비교

- 선택 — 기준 적용

- 동결 — frozen.json

- Test — 정책 고정 후 평가

각 단계의 입력과 출력, 검증 조건을 구별한다.

## P10-S04 시연: 선택·저장 및 W01

기존 코드의 설명용 발췌 또는 자체 예시 (단독 실행용 아님)

```python

# train.py 발췌, 실행 전 권리 HOLD
selected = max(evidence['runs'],
    key=lambda r: (r['val']['f1'] or 0,
                   r['val']['coverage'] or 0))

```

- val F1 우선

- coverage 다음 기준

- 최종 정책은 적용 전 검토

실제 실행은 기존 검증된 워크북의 안내를 따른다.

## P10-S05 팀 실습: 선택·저장 및 W01

10분 기본 활동 (2~3인 팀)

### 기본 학습·실습

1. frozen.json 구조와 해시 계획 작성

2. val 선택 근거 기록

3. 20분 일반 개념 복습

### 선택 심화

- 실패 실험과 재현 정보 기록

- 비용별 선택 기준 논의

E10 제출. 가상·합성·실제 관측 및 실행 상태 구분.

## P10-S06 W01은 공식 평가 확정 전 HOLD

결과 해석과 제출물 확인

- E10 — 선택 근거

- W01 — 20분 제안, 현재 복습

- 시험 — 기관 회신 후

개인 서술형 공식 시험에 AI 금지. 현재 공식 문항·정답 없음.

## 실행 경로와 대체 운영

수동 자료 분석·설계 활동. 명령 없음; 코드 조각은 설명용이며 실제 실행이 필요한 경우 기존 승인 실습 경로를 사용한다.

## 제출과 검증

E10: 팀/개인 ID, 입력·예측·관측/미실행, 근거/해석, AI 사용 및 검증, 상태(PASS/FAIL/NOT_RUN/HOLD). 기본 완료 후 심화 선택, 미수행 감점 없음. 기존 실제 제조 학습·독립 평가 NOT_RUN, 원본/권리/그룹 HOLD, 공식 평가 HOLD, Windows 제외 NOT_RUN.

## 출처

- [P08_DAY2_LECTURE_KO.md](../../P08_DAY2_LECTURE_KO.md)

- [P04_SESSION_PLAN_KO.md](../../P04_SESSION_PLAN_KO.md)

- [P07_STUDENT_LAB_GUIDE_KO.md](../../P07_STUDENT_LAB_GUIDE_KO.md)

- [P05_EXECUTION_EVIDENCE_KO.md](../../P05_EXECUTION_EVIDENCE_KO.md)

- [p05_lab/train.py](../../p05_lab/train.py)

- [p05_lab/student/synthetic_colab.ipynb](../../p05_lab/student/synthetic_colab.ipynb)
