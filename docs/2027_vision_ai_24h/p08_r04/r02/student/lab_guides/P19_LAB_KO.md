# P19 — 동일 test 모델 비교 · R04-R02 학생용 실습

**X19 / SIM13 / E19** · 교육용 자체 CPU 계산, 제조 결과 아님. 기존 교시 범위·NCS·운영 유지. [R01 실습 가이드](../../../student/lab_guides/P19_LAB_KO.md)는 기존 활동의 기준이다.

## 목표와 예측
동일 test 및 동결된 policy로 비교해야 한다. 자동 판정 0건이면 조건부 지표를 계산할 수 없다. 기존 S0/S1 각 16 REVIEW, 유효성 FAIL 그대로. 결과 계산 전 입력과 관측값을 스스로 예상한다.

## 기본 학습·실습 (20분 실습 슬롯 내)
1. R02 루트에서 Python 3으로 다음 명령 실행(설치/외부 데이터 없음). 또는 [오프라인 HTML](../simulations/Vision_AI_Interactive_Lab_KO_R02.html)을 열어 P19 선택.
2. 먼저 예측을 기록하고 실행, 결과 JSON의 `recall` 관찰.
3. 손계산: coverage=0/16=0; P/R/F1 분모 0 → N/A. 기준 관측값: `null`.
4. 결과의 의미: 기존 S0/S1 각 16 REVIEW, 유효성 FAIL 그대로. 실제 제조 성능 수치가 아니다.

```bash
python examples/run_examples.py P19
```

코드: [run_examples.py](../../examples/run_examples.py)에서 `compute('SIM13', p)`의 분기를 찾는다. 입력 계약 검증 → 계산 → 결과 dict → status 순으로 읽는다. HTML 같은 수식/데이터와 비교한다.

## 선택 심화·Mutation M19
정상 실행 → 변경 예측 → 아래 한 변수만 변경 → 증상·원인 가설 → 수정 → 원래 명령으로 회귀.
```bash
python examples/run_examples.py P19 --set tp=1
```
tp=1의 별도 가상 분모 변화와 비교 가능성 설명. 가상 tp 추가는 별도 가정이며 기존 16건 실측을 수정하지 않는다. 기존 R01 실습과 실제 검사 입출력 계약도 대조한다. 
- 힌트 1: 관측 키와 바꾼 입력 변수 사이의 메커니즘을 먼저 설명.
- 힌트 2: `compute`의 SIM13 분기에서 `recall` 출력으로 이어지는 조건/분모/중간값을 추적.
- 최종 해설은 강사 확인 후 제공. 공식 평가 정답은 아님.

## Evidence E19
팀원별 역할: 예측·실행·검증(2인일 경우 역할 겸임). JSON/내보내기, 변경 전후 입력/출력, 손계산, 원인 가설, 복구, 해석, AI가 제시한 코드의 검증 근거를 제출한다. 공통 형성평가: 입력 계약·계산 일치·해석·복구·scope를 확인. 선택 심화는 별도 피드백. 실제 제조 데이터, 무료 Colab GPU, Windows 결과는 이 계산으로 대체하지 않는다.
