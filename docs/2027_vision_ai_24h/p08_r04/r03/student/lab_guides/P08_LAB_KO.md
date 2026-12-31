# P08 — 재학습 준비·체크포인트 · R04-R03 학생용 실습

**X08 / SIM09 / E08** · 교육용 자체 CPU 계산, 제조 결과 아님. 기존 교시 범위·NCS·운영 유지. [R01 실습 가이드](../../../student/lab_guides/P08_LAB_KO.md)는 기존 활동의 기준이다.

## 목표와 예측
동결은 파라미터 갱신을 막는다. BatchNorm running stats는 train/eval 모드에 별도로 의존한다. 초기 checkpoint 해시, class map, 설정과 모드 기록. 결과 계산 전 입력과 관측값을 스스로 예상한다.

## 기본 학습·실습 (20분 실습 슬롯 내)
1. 먼저 형제 디렉터리 r02 루트에서 Python 3으로 다음 명령 실행(설치/외부 데이터 없음). 또는 [오프라인 HTML](../simulations/Vision_AI_Interactive_Lab_KO_R03.html)을 열어 P08 선택.
2. 먼저 예측을 기록하고 실행, 결과 JSON의 `updated` 관찰.
3. 손계산: freeze=1 → w′=2; 해제 시 w−lr·g. 기준 관측값: `2`.
4. 결과의 의미: 초기 checkpoint 해시, class map, 설정과 모드 기록. 실제 제조 성능 수치가 아니다.

```bash
python examples/run_examples.py P08
```

코드: [run_examples.py](../../../r02/examples/run_examples.py)에서 `compute('SIM09', p)`의 분기를 찾는다. 입력 계약 검증 → 계산 → 결과 dict → status 순으로 읽는다. HTML 같은 수식/데이터와 비교한다.

## 선택 심화·Mutation M08
정상 실행 → 변경 예측 → 아래 한 변수만 변경 → 증상·원인 가설 → 수정 → 원래 명령으로 회귀.
```bash
python examples/run_examples.py P08 --set freeze=0
```
freeze만 해제 후 차이를 기록; BN 상태 별도 설명. 같은 파일 이름이 동일 checkpoint를 뜻하지 않는다. 기존 R01 실습과 실제 검사 입출력 계약도 대조한다. 
- 힌트 1: 관측 키와 바꾼 입력 변수 사이의 메커니즘을 먼저 설명.
- 힌트 2: `compute`의 SIM09 분기에서 `updated` 출력으로 이어지는 조건/분모/중간값을 추적.
- 최종 해설은 강사 확인 후 제공. 공식 평가 정답은 아님.

## Evidence E08
팀원별 역할: 예측·실행·검증(2인일 경우 역할 겸임). JSON/내보내기, 변경 전후 입력/출력, 손계산, 원인 가설, 복구, 해석, AI가 제시한 코드의 검증 근거를 제출한다. 공통 형성평가: 입력 계약·계산 일치·해석·복구·scope를 확인. 선택 심화는 별도 피드백. 실제 제조 데이터, 무료 Colab GPU, Windows 결과는 이 계산으로 대체하지 않는다.


## R03 실제 CPU 코드 연결 (LAB14)
- 먼저 파일 이름만으로 모델 동일성을 보증하지 못한다.
- 흐름: state_dict 직렬화 → 구조 로드 → 출력 비교.
- r03 디렉터리에서 `python labs/mechanism_labs.py --lab LAB14` 실행.
- 코드에서 `b.load_state_dict(torch.load(path,weights_only=True))` 관련 행과 출력의 대응을 확인한다.
- 실행 전에 가설, 실행 뒤 관찰값과 원인을 E08에 기록한다.
- 선택 심화: 클래스 맵과 전처리 계약 해시 추가.
- 제한: 임시 자체 가중치만 생성, 외부 권리 미해제.
