# P05 — 초기 학습과 손실

Day 1 / NCS N4 / E05 / R01 10–11 / R03 26–31

50분: 문제·예측/개념/시연/실습/피드백 = 5/10/5/25/5분

## 학습 목표

초기 모델은 정답과 다른 예측을 할 수 있다. 오차를 이용해 학습한다. 실제 M0/M1/M2 NOT_RUN, 권리·그룹 HOLD. 기존 수치를 제조 성능으로 해석하지 않는다.

## P05-S01 학습은 왜 여러 번 반복하는가?

초기 모델은 정답과 다른 예측을 할 수 있다. 오차를 이용해 학습한다.

- 입력 — 이미지와 정답 — 정답: NG

- 예측 — 모델의 클래스 점수 — 초기 예측: 가상

- 갱신 — 손실과 기울기 — 파라미터 변화

예측: train loss가 낮아지면 val 성능도 반드시 높아질까?

## P05-S02 배치, epoch, 손실

훈련 데이터는 배치 단위로 처리하며 epoch는 한 번의 전체 순회이다.

- Batch — 한 번의 갱신에 쓰는 표본 묶음

- Epoch — 학습 데이터 전체를 한 번 순회

- Loss — 예측과 정답의 불일치 측정

P05 합성 설정: 224 px, batch 32, epoch 5. 실제 제조 모델과 구분.

## P05-S03 학습 루프의 내부 동작

forward로 logits 계산, loss에서 기울기 계산, optimizer로 갱신

- Forward — 모델 logits

- Loss — 정답과 비교

- Backward — 기울기 계산

- Optimizer — 파라미터 갱신

다음 batch에서 갱신된 모델 사용. val은 별도 평가, test는 동결 전 미사용.

## P05-S04 시연: PyTorch 학습 루프

P05 train.py의 핵심 구간을 설명용으로 간소화

```python

opt.zero_grad()
logits = m(x.to(device))
loss = nn.functional.cross_entropy(logits, y.to(device))
loss.backward()
opt.step()

```

- zero_grad: 이전 기울기 초기화

- cross_entropy: logits와 정답 비교

- backward / step: 기울기 계산 / 갱신

이 코드 조각은 단독 실행용이 아니다. 승인 전 제조 M0 실행 금지.

## P05-S05 팀 실습: 합성 학습 기록 분석

25분 기본 활동: 무료 Colab GPU 사용 가능 시에만 신규 실행

### 기본 학습·실습

1. P05 synthetic_colab.ipynb 열기

2. S0/S1 설정·loss·시간·해시 확인

3. GPU 미배정 시 기존 합성 관측 분석

### 선택 심화

- seed 변경 영향 가설 작성

- 시간 차이만으로 속도 우열 판단 가능한지 토의

E05 실행환경·시간·loss·checkpoint hash 또는 NOT_RUN

## P05-S06 실행 성공과 검사 유효성

P05 기존 관측: 자체 합성, 무료 Colab T4 (제조 모델 학습 아님)

- S0 — 학습 2.209초 — val accuracy 0.5

- S1 — 학습 0.580초 — val accuracy 0.5

- 독립 합성 test — 각 16건 모두 REVIEW — coverage 0 / 유효성 FAIL

실제 M0/M1/M2 NOT_RUN, 권리·그룹 HOLD. 기존 수치를 제조 성능으로 해석하지 않는다.

## 실행 경로와 대체 운영

[합성 Colab](../../p05_lab/student/synthetic_colab.ipynb)에서 승인된 무료 GPU가 있을 때만 Run all. 배정 실패 시 기존 합성 관측을 분석. 제조 실제 학습은 승인 전 금지.

## 제출과 검증

E05: 팀/개인 ID, 입력·예측·관측/미실행, 근거/해석, AI 사용 및 검증, 상태(PASS/FAIL/NOT_RUN/HOLD). 기본 완료 후 심화 선택, 미수행 감점 없음. 기존 실제 제조 학습·독립 평가 NOT_RUN, 원본/권리/그룹 HOLD, 공식 평가 HOLD, Windows 제외 NOT_RUN.

## 출처

- [P08_DAY1_LECTURE_KO.md](../../P08_DAY1_LECTURE_KO.md)

- [P04_SESSION_PLAN_KO.md](../../P04_SESSION_PLAN_KO.md)

- [P07_STUDENT_LAB_GUIDE_KO.md](../../P07_STUDENT_LAB_GUIDE_KO.md)

- [P05_EXECUTION_EVIDENCE_KO.md](../../P05_EXECUTION_EVIDENCE_KO.md)

- [p05_lab/train.py](../../p05_lab/train.py)

- [p05_lab/student/synthetic_colab.ipynb](../../p05_lab/student/synthetic_colab.ipynb)
