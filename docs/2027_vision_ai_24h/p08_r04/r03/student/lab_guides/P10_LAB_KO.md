# P10 — 선택·저장 및 W01 · R04-R03 학생용 실습

**X10 / SIM14 / E10** · 교육용 자체 CPU 계산, 제조 결과 아님. 기존 교시 범위·NCS·운영 유지. [R01 실습 가이드](../../../student/lab_guides/P10_LAB_KO.md)는 기존 활동의 기준이다.

## 목표와 예측
val에서 lo/hi를 선택하고 test 전에 policy를 동결한다. 가상 정책은 경계 hi부터 NG다. P05 실코드는 lo<hi; W01 공식 평가 HOLD. 결과 계산 전 입력과 관측값을 스스로 예상한다.

## 기본 학습·실습 (10분 실습 슬롯 내)
1. 먼저 형제 디렉터리 r02 루트에서 Python 3으로 다음 명령 실행(설치/외부 데이터 없음). 또는 [오프라인 HTML](../simulations/Vision_AI_Interactive_Lab_KO_R03.html)을 열어 P10 선택.
2. 먼저 예측을 기록하고 실행, 결과 JSON의 `decision` 관찰.
3. 손계산: score=.60≥hi=.60; NG. 기준 관측값: `"NG"`.
4. 결과의 의미: P05 실코드는 lo<hi; W01 공식 평가 HOLD. 실제 제조 성능 수치가 아니다.

```bash
python examples/run_examples.py P10
```

코드: [run_examples.py](../../../r02/examples/run_examples.py)에서 `compute('SIM14', p)`의 분기를 찾는다. 입력 계약 검증 → 계산 → 결과 dict → status 순으로 읽는다. HTML 같은 수식/데이터와 비교한다.

## 선택 심화·Mutation M10
정상 실행 → 변경 예측 → 아래 한 변수만 변경 → 증상·원인 가설 → 수정 → 원래 명령으로 회귀.
```bash
python examples/run_examples.py P10 --set score=0.59
```
score=.59 경계 비교 후 동결 필요성 설명. test로 임계값을 수정하면 독립 평가가 소진된다. 기존 R01 실습과 실제 검사 입출력 계약도 대조한다. 
- 힌트 1: 관측 키와 바꾼 입력 변수 사이의 메커니즘을 먼저 설명.
- 힌트 2: `compute`의 SIM14 분기에서 `decision` 출력으로 이어지는 조건/분모/중간값을 추적.
- 최종 해설은 강사 확인 후 제공. 공식 평가 정답은 아님.

## Evidence E10
팀원별 역할: 예측·실행·검증(2인일 경우 역할 겸임). JSON/내보내기, 변경 전후 입력/출력, 손계산, 원인 가설, 복구, 해석, AI가 제시한 코드의 검증 근거를 제출한다. 공통 형성평가: 입력 계약·계산 일치·해석·복구·scope를 확인. 선택 심화는 별도 피드백. 실제 제조 데이터, 무료 Colab GPU, Windows 결과는 이 계산으로 대체하지 않는다.

공식 W01/W02 평가 슬롯 20분은 HOLD. 승인 전 일반 복습 및 피드백으로 임시 운영; 생성형 AI는 공식 개인 서술형 시험 금지.


## R03 실제 CPU 코드 연결 (LAB18)
- 먼저 test를 보고 기준을 고르면 누수가 된다.
- 흐름: validation에서 정책 고정 → test는 평가만.
- r03 디렉터리에서 `python labs/mechanism_labs.py --lab LAB18` 실행.
- 코드에서 `policy(score,lo=.4,hi=.6)` 관련 행과 출력의 대응을 확인한다.
- 실행 전에 가설, 실행 뒤 관찰값과 원인을 E10에 기록한다.
- 선택 심화: 정책 변경 이력 및 test 비접촉 설계.
- 제한: 공식 W01 기준 HOLD.
