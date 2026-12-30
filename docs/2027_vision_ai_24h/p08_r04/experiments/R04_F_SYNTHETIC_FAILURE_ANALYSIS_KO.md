# R04-F — R03 합성 실패 진단 및 재현
## 관측
R03 S0/S1 Tesla T4 실행 PASS이나 train loss 감소, val accuracy 각 .5, val/test 모두 16 REVIEW, 자동 coverage 0, 조건부 precision/recall/F1 null. 기존 FAIL 유지. 점수별 raw logits/분포는 기존 로그에서 확인 불가. 원인 확정 금지.
## 경쟁 가설과 통제 실험(새 holdout 평가 전)
| 가설 | validation-only 실험 | 실제 관측 |
|---|---|---|
| 정답/이미지 생성 계보 | split/label별 이미지 수·표본 시각 비교·고유 해시 검사 | P07 별도 fixture group/hash 검수 PASS, R03 neural 데이터 확인 NOT_RUN |
| train↔val 전처리/채널 | transform 결과 shape/dtype/min/max 동일 여부 | P07 mock resize 실행 PASS; R03 neural 일치 실측 NOT_RUN |
| BN·eval 모드 | 동일 val tensor, train/eval에서 score 변화 비교(한 변수) | M04 개념 수치 차이; torch 실험 NOT_RUN |
| 학습 손실과 분리도 | 동일 초기화, epoch별 train/val confusion·class별 logit 표 | 기존 val .5; 원인 확인 불가 |
| 임계값 정책 | val score histogram과 coverage/오검·미검 비교, 기준 사전 동결 | R03 val coverage 0; 분포 없음, 새 val 실험 NOT_RUN |
## 새로운 로컬 CPU 근거
기존 P07 source Git blob SHA 일치, 새 독립 프로세스 2회 실행 결과 동일. P05 test_core 5/5. 이는 실제 제조 모델 및 MobileNet 학습이 아니라 생성 이미지·mock score·판정 엔진 경로의 재현성 확인이다. R03 모델 유효성 FAIL 해제 불가.
## Q07 기준안(별도 승인 필요)
제안: 교육용 새 합성 holdout 자동 판정 coverage ≥80%, 전체 NG 중 NG 자동검출 ≥90%, 전체 OK 중 NG 오판 ≤10%, ERROR 0. 전체 NG/OK 분모와 REVIEW/ERROR 별도 보고, 조건부 precision/recall/F1 병기. 예제 크기가 작으면 단 한 건에 비율이 크게 변하므로 count/CI 및 표본 규모를 명시. 이 값은 제조 합격·기관 기준이 아님. 승인 전에 새 독립 test 실행/튜닝 금지. validation-only 비교 및 사전 고정된 새 holdout seed/manifest/hash 준비 가능.
## 보류
현재 Linux에 Torch/Torchvision 미설치; 새로운 승인 무료 Colab GPU 세션 학습은 NOT_RUN(기존 결과만 사용). 제조 VisA 그룹 근거/권리/기관 반입 HOLD, 제조 M0/M1/M2·독립 평가·BOLTS 실제 추론 NOT_RUN. Windows 실제 실행 제외.

현재 Colab 웹 접속 상태에서 Sign in 표시 확인. 승인된 무료 계정의 세션 연결 후 val-only 진단 노트북 실행 필요.

### 추가 실제 CPU 데이터 생성 규칙 감사
R03의 자체 합성 generator를 train 64·val 16에 대해서만 PIL로 다시 구성해 픽셀 해시를 계산했다. 원본의 좌상단 고유 마커를 포함한 raw pixel 80개는 중복 없음이나, 마커를 제외하면 train 내부 동일 장면 1개 그룹(train-2, train-50)이 발견됨. train↔val 동일 장면은 이번 검사에서는 발견되지 않았다. 한 픽셀 마커로 해시가 달라지는 사실은 물리 그룹/장면 독립성 증명이 아님. 이 중복만으로 기존 FAIL 원인이라고 결론내릴 수 없다. [실행 근거](r03_synthetic_train_val_generator_audit.json). 독립 test 데이터는 재생성하거나 튜닝하지 않았다.
