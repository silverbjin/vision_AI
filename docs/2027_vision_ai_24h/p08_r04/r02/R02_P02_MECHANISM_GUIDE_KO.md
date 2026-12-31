# 내부 메커니즘 및 수치 탐구

기존 교시 주제 내의 교육용 단순 모델. 실제 제조 학습/독립 평가 NOT_RUN.

## P01 검사 문제와 모델 선택

기본 목표: 부품별 confidence는 탐지 후보의 점수다. 제조 기준은 통과한 Bolt/Nut의 요구 수량을 별도로 대조한다.

손계산: 0.9≥0.5, 0.3<0.5; 관측 (1,0), 요구 (1,1)

현장 적용과 한계: 조립 누락은 위치·클래스·수량이 필요하다. 누락: threshold 변경 전 클래스와 실제 누락 여부를 확인.



교시 흐름(분): [5, 15, 10, 15, 5] · 기존 E01 활동 유지.

## P02 v0 분할·데이터 계보

기본 목표: 한 제품의 여러 사진은 동일 독립 그룹으로 묶고, train/val/test 간 그룹 교집합을 금지한다.

손계산: train A, val B, test C; 교집합 ∅

현장 적용과 한계: 제품 ID와 촬영 세션의 계보를 기록. 파일 hash만 일치/불일치로 물리 그룹을 판단할 수 없다.



교시 흐름(분): [5, 10, 10, 20, 5] · 기존 E02 활동 유지.

## P03 환경·입력 형식

기본 목표: RGB/BGR 순서와 HWC→CHW 축 변환은 별개다. 1픽셀 가상 입력에서 채널 축을 먼저 확인한다.

손계산: HWC (1,1,3): [200,80,30]; CHW (3,1,1)

현장 적용과 한계: OpenCV 프레임을 RGB로 변환 후 학습 전처리와 일치. shape가 같아도 R/B가 바뀌면 의미가 바뀐다.



교시 흐름(분): [5, 10, 10, 20, 5] · 기존 E03 활동 유지.

## P04 전이학습과 초기 설정

기본 목표: 공간 필터는 국소 영역의 가중합을 반복한다. depthwise는 채널마다 공간 필터, pointwise 1×1은 채널 결합이다.

손계산: 3×3 입력, 2×2 all-one, 첫 창 1+2+4+5=12; 출력 2×2

현장 적용과 한계: MobileNetV3 전이학습에서 특징과 새 head를 구분. stride 변경은 출력 크기를 바꾼다; freeze와 BN mode는 별도.

### 메커니즘 심화
- 표준 3×3 conv 파라미터(편향 제외): Cin=2, Cout=4이면 3×3×2×4=72. depthwise multiplier=1은 3×3×2=18, pointwise는 1×1×2×4=8 → 총 26. 양쪽 함수가 일반적으로 동일한 것은 아니다. 연산량 감소가 GPU 지연 감소를 보장하지 않는다.
- SIM05: x=2,y=3,wx=2,wy=1,p=1,q=2 → 채널별 4와 3 → 4+6=10. 실제 MobileNetV3 전체를 표현하지 않는다.
- Inverted residual: 1×1 채널 확장 → depthwise → (선택적 SE/activation) → 1×1 선형 투영. stride=1이고 입출력 shape가 같을 때 residual 가능. SE는 채널 요약 후 채널별 게이트를 곱한다. h-swish(x)=x·clip(x+3,0,6)/6 (x=-2 → -1/3, x=0 → 0, x=3 → 3). 모델 모든 block에 SE와 h-swish가 있는 것은 아니다.
- 전이학습: head 교체 후 backbone 동결, 필요 시 승인된 범위 해제. requires_grad=False는 BN running stats 고정을 보장하지 않는다. frozen BN의 train/eval 모드 명시; eval 자체는 autograd 비활성화가 아니다. 실제 PyTorch/weight 실행 NOT_RUN.
- 코드 읽기: SIM03 입력 a 3×3, 내부 dy/dx 합산, 외부 y/x stride. 출력 식 floor((H+2P−D(K−1)−1)/S+1). 여기 P=0,D=1,K=2,H=3. 이후 SIM09 동결 비교. 기본 이해는 X04 먼저, 심화는 시간 여유 시.

교시 흐름(분): [5, 15, 10, 15, 5] · 기존 E04 활동 유지.

## P05 초기 학습과 손실

기본 목표: 두 logits [0,w·x]에서 softmax 정답 확률로 CE를 결정한다. grad=(p−y)x, SGD가 w를 갱신한다.

손계산: z=0; p=.5; L=ln2≈.693; grad=−1; w′=.1

현장 적용과 한계: 실제 PyTorch는 logits를 CE에 직접 입력; 코드 예시는 CPU 수치 모형. zero_grad 생략 시 gradient 누적; loss 감소는 검증 성능과 별개.

### 메커니즘 심화
- 두 logits [0,z]에서 p=e^z/(1+e^z); CE=−log p (y=1). 안정적인 표현 max(z,0)−yz+log(1+exp(−|z|)). 미분 dp/dz=p(1−p), dL/dz=p−y, dz/dw=x. 초기 w=0, x=2, y=1, η=.1 → g=-1, w=.1, 새 z=.2, 새 CE≈.5981. finite difference 확인은 qa/test_examples.py.
- 실제 PyTorch 순서(의사 코드, 여기서 torch 미실행): optimizer.zero_grad(); logits=model(x); loss=criterion(logits,y); loss.backward(); optimizer.step(). CE는 raw logits와 정답 index를 이용한다; 별도 softmax를 먼저 하면 loss 의미가 달라진다. training mode와 eval/no_grad 역할은 별도. 모델 선택은 validation만.
- epoch는 dataset 반복, batch는 갱신에 쓰는 묶음. Mini batch의 평균 loss는 예제 1개와 다를 수 있다. 손계산은 gradient 하나의 원리이며 실제 제조 데이터 학습의 지표가 아니다.

교시 흐름(분): [5, 10, 5, 25, 5] · 기존 E05 활동 유지.

## P06 곡선 해석과 일반화

기본 목표: 가상 train loss는 감소하면서 val loss가 증가할 수 있다. 차이는 일반화 실패의 가설이지 원인 확정이 아니다.

손계산: train=1/5=.2; val=.25+.06·|4−4|=.25

현장 적용과 한계: checkpoint는 val에서 선택하고 test를 격리. 동일 split, 평가 모드, 라벨 확인 후 원인을 가설로 기록.



교시 흐름(분): [5, 10, 10, 20, 5] · 기존 E06 활동 유지.

## P07 단일 인자 조율

기본 목표: 학습률은 기울기 반대 방향 갱신의 크기다. L=x²의 경우 x′=(1−2lr)x.

손계산: 4−.1×8=3.2; loss=10.24

현장 적용과 한계: M0/M1은 한 설정만 변경하고 동일 초기 조건 사용. LR>1이면 절댓값이 커지는 단순 예제; CNN에 일반화 금지.



교시 흐름(분): [5, 15, 10, 15, 5] · 기존 E07 활동 유지.

## P08 재학습 준비·체크포인트

기본 목표: 동결은 파라미터 갱신을 막는다. BatchNorm running stats는 train/eval 모드에 별도로 의존한다.

손계산: freeze=1 → w′=2; 해제 시 w−lr·g

현장 적용과 한계: 초기 checkpoint 해시, class map, 설정과 모드 기록. 같은 파일 이름이 동일 checkpoint를 뜻하지 않는다.



교시 흐름(분): [5, 10, 10, 20, 5] · 기존 E08 활동 유지.

## P09 M1 비교

기본 목표: 다른 학습률의 효과를 비교하려면 시작값, 반복 수, 데이터, 평가 기준을 고정한다.

손계산: 4→3.2→2.56; 2회 업데이트

현장 적용과 한계: 기존 S0/S1 합성 관측은 실제 M1과 분리. 시간과 성능의 차이만으로 특정 원인 확정 불가.



교시 흐름(분): [5, 10, 5, 25, 5] · 기존 E09 활동 유지.

## P10 선택·저장 및 W01

기본 목표: val에서 lo/hi를 선택하고 test 전에 policy를 동결한다. 가상 정책은 경계 hi부터 NG다.

손계산: score=.60≥hi=.60; NG

현장 적용과 한계: P05 실코드는 lo<hi; W01 공식 평가 HOLD. test로 임계값을 수정하면 독립 평가가 소진된다.



교시 흐름(분): [5, 5, 5, 10, 5] + 20분 기관 HOLD 슬롯 일반 복습 · 기존 E10 활동 유지.

## P11 판정 기준·실물 촬영 설계

기본 목표: 촬영 조건이 변하면 가상 점수 분포가 이동할 수 있다. 실제 분포 변화는 현장 측정이 필요하다.

손계산: clip([.1,.2,.8,.9]+.2,0,1)

현장 적용과 한계: 허용 흠집 기준은 제조 담당자의 정의·라벨 근거와 함께. 점수 이동 원인을 조명·배경·초점으로 분리해 가설.



교시 흐름(분): [5, 15, 10, 15, 5] · 기존 E11 활동 유지.

## P12 라벨링 및 분류

기본 목표: 학습과 추론에 같은 class-map 계약이 필요하다. 인덱스 자체에는 NG의 의미가 없다.

손계산: target=1, map [OK,NG] → NG

현장 적용과 한계: 라벨 버전·매핑·검토 사유 보존. map이 뒤바뀌면 동일 logit 인덱스가 반대 결함 판정.



교시 흐름(분): [5, 10, 10, 20, 5] · 기존 E12 활동 유지.

## P13 이미지 전처리

기본 목표: 공간 resize, 픽셀 스케일, 채널별 정규화는 서로 다른 연산이다.

손계산: (128/255−.5)/.5≈.003922

현장 적용과 한계: 학습·추론 입력에서 같은 RGB 및 normalize 사용. std=0은 잘못된 정규화 계약; 종횡비 유지와 별도.



교시 흐름(분): [5, 10, 10, 20, 5] · 기존 E13 활동 유지.

## P14 증강과 불균형

기본 목표: 수평반전 시 0-based 픽셀 좌표는 W−1−x로 이동한다. 이미지와 bbox/mask 변환을 일치시킨다.

손계산: 5−1−1=3

현장 적용과 한계: train만 확률 증강; val/test는 결정적 전처리. 변환 이후 결함이 보이지 않으면 라벨 의미를 재검토.



교시 흐름(분): [5, 15, 10, 15, 5] · 기존 E14 활동 유지.

## P15 v1 데이터 구축

기본 목표: v1에서 train/val을 수정해도 독립 test 행, 그룹, 해시, 라벨은 고정한다.

손계산: 가상 fixed test T1=NG 일치

현장 적용과 한계: 변경 전후 manifest fingerprint 대조. test label 변경은 비교 실패; 새 holdout 필요 여부 결정.



교시 흐름(분): [5, 10, 10, 20, 5] · 기존 E15 활동 유지.

## P16 M2 데이터 개선 실험

기본 목표: M2 가설은 데이터 개선 효과다. M1 초기 상태·LR·평가를 고정하고 train/val만 변경한다.

손계산: 픽셀 x=0, flip=0 → 0; 변경 시 반대쪽

현장 적용과 한계: 실제 M2 NOT_RUN; 증강 좌표 실험은 가상. 데이터와 LR 동시 변경은 원인 분리 불가.



교시 흐름(분): [5, 10, 10, 20, 5] · 기존 E16 활동 유지.

## P17 혼동행렬·coverage

기본 목표: NG positive. 자동 판정 4건의 혼동행렬과 전체 6회 시도를 분리한다. REVIEW/ERROR는 전체 분모에 포함한다.

손계산: P=1/2, R=1/2, F1=1/2; coverage=4/6

현장 적용과 한계: 생산 리포트에 자동 판정·보류·오류 수와 분모 제시. 분모 0은 N/A; 조건부 recall을 전체 NG 검출률로 오해 금지.

### 메커니즘 심화
- NG positive. 자동 판정 confusion matrix 행 정답/열 예측: [[TN,FP],[FN,TP]]. TP=TN=FP=FN=1이면 P=R=F1=.5; REVIEW=ERROR=1, 전체 6, 자동 4, Coverage=4/6. Precision/Recall은 자동 판정 범위의 조건부 수치; 모든 NG의 end-to-end recall을 구하려면 REVIEW/ERROR의 정답 NG 수도 필요하다. 현재 예제는 그것을 제공하지 않으므로 N/A.
- 분모 0이면 N/A(null), 0.0으로 해석하지 않는다. REVIEW/ERROR를 지우거나 OK로 바꾸지 않는다. 합성 S0/S1 coverage=0/16 기존 FAIL 그대로, 제조 성능 NOT_RUN.
- 변경 후 recall이 그대로여도 coverage가 줄어들 수 있다. threshold는 validation에서만 정하고 test는 비교 전 동결한다.

교시 흐름(분): [5, 15, 10, 15, 5] · 기존 E17 활동 유지.

## P18 오검·미검 사례 분석

기본 목표: 오검·미검은 정답과 최종 자동 판정의 조합이다. 유효 입력 여부를 먼저 확인한다.

손계산: 가상 score .2<.4 → OK

현장 적용과 한계: 정답 NG에서 OK이면 FN; 오류는 별도. if invalid면 ERROR; 점수만으로 원인 확정 불가.



교시 흐름(분): [5, 10, 10, 20, 5] · 기존 E18 활동 유지.

## P19 동일 test 모델 비교

기본 목표: 동일 test 및 동결된 policy로 비교해야 한다. 자동 판정 0건이면 조건부 지표를 계산할 수 없다.

손계산: coverage=0/16=0; P/R/F1 분모 0 → N/A

현장 적용과 한계: 기존 S0/S1 각 16 REVIEW, 유효성 FAIL 그대로. 가상 tp 추가는 별도 가정이며 기존 16건 실측을 수정하지 않는다.



교시 흐름(분): [5, 10, 10, 20, 5] · 기존 E19 활동 유지.

## P20 객체탐지 비교 미니

기본 목표: 탐지 후보의 점수 필터 및 중복 제거와 제품 수량 판정은 별도다. 단순 예제는 클래스당 한 후보.

손계산: Bolt .9 통과, Nut .3 제외; 1+0 vs 요구 2

현장 적용과 한계: BOLTS/YOLO 실제 mAP·가중치 검증 NOT_RUN. IoU/NMS는 SIM15/16의 같은 클래스 중복 예제; 수량은 후속 규칙.

### 메커니즘 심화
- YOLO11s 계획: Results.boxes.xyxy, .conf, .cls를 공식 문서로 확인; 실제 BOLTS/YOLO11s API 버전·후처리/학습 NOT_RUN/HOLD. X20은 각 클래스 1개 후보 점수의 필터·수량만 모델링한다.
- SIM15: A=[0,0,10,10], B=[3,0,13,10], 교집합 70, 합집합 130, IoU=7/13≈.53846. SIM16은 교육용 두 same-class 후보의 NMS; threshold=.5일 때 중복 억제 예시. 실제 구현의 class-aware/agnostic, end-to-end 및 NMS 조건은 버전·설정별 확인 필요.
- 검출된 후보와 제품 요구수량은 분리한다. 기준 confidence를 낮추어 OK가 되어도 진짜 Nut이 있는지 증명하지 않는다. 승인된 independent test 및 중복/오검/누락/손상 입력을 평가한다.

교시 흐름(분): [5, 10, 15, 15, 5] · 기존 E20 활동 유지.

## P21 공통 검사 엔진

기본 목표: decode→preprocess→score→policy. 읽기 또는 형식 오류는 점수보다 우선한다.

손계산: valid=1, score .2<.4 → OK

현장 적용과 한계: 파일·카메라 공통 검사 엔진의 상태 규격. invalid에서는 ERROR, 절대 기본 OK로 대체하지 않음.



교시 흐름(분): [5, 10, 10, 20, 5] · 기존 E21 활동 유지.

## P22 파일·카메라 입력과 사용자 화면

기본 목표: 직렬 흐름의 1프레임 전체 지연은 각 단계 지연의 합이다. throughput은 실제 측정 구간과 다를 수 있다.

손계산: 20+10+40+10+20=100ms; 직렬 가정 1000/100=10FPS

현장 적용과 한계: 640×480 10FPS는 목표; Windows 실측 NOT_RUN. 실제 웹캠 FPS는 capture/display/큐·병렬 처리 포함 측정 필요.



교시 흐름(분): [5, 10, 10, 20, 5] · 기존 E22 활동 유지.

## P23 개선 및 결과보고서

기본 목표: 관측·가설·재검증을 분리한다. 가상 score 변화는 모델 추론이 아니다.

손계산: clip([.1−.1,.2+.1,.8−.1,.9+.1])

현장 적용과 한계: 검사 보고서에 scope, run, 정책, 분모 및 제한 포함. 기존 FAIL을 덮어쓰지 않고 재실행 ID 및 조건 기록.



교시 흐름(분): [5, 10, 10, 20, 5] · 기존 E23 활동 유지.

## P24 발표·피드백 및 W02

기본 목표: 팀 산출물과 각 개인의 의사결정 근거는 다른 학습 증거다. 모호한 점수는 보류 정책을 적용한다.

손계산: .4≤.5<.6 → REVIEW

현장 적용과 한계: 공식 W02 기관 HOLD; 팀 형성평가와 구분. 개별 설명은 팀 자동 결과를 복사하지 않음.



교시 흐름(분): [5, 5, 5, 10, 5] + 20분 기관 HOLD 슬롯 일반 복습 · 기존 E24 활동 유지.

## 출처 대조
- [MobileNetV3 (Howard et al. 2019)](https://openaccess.thecvf.com/content_ICCV_2019/papers/Howard_Searching_for_MobileNetV3_ICCV_2019_paper.pdf): inverted residual/SE/h-swish는 특정 block에서 사용; 원 논문 구조와 단순화 구분
- [Torchvision MobileNetV3-Small](https://docs.pytorch.org/vision/stable/models/generated/torchvision.models.mobilenet_v3_small.html): 구조 및 weight API 확인; 가중치 사용권/설치 미검증
- [PyTorch Conv2d](https://docs.pytorch.org/docs/stable/generated/torch.nn.Conv2d.html): groups=in_channels인 depthwise; 출력 수식/계약
- [PyTorch Autograd mechanics](https://docs.pytorch.org/docs/stable/notes/autograd.html): eval은 gradient off와 별개; requires_grad 동결
- [PyTorch CrossEntropyLoss](https://docs.pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html): 입력 unnormalized logits; 클래스 index
- [Ultralytics Predict](https://docs.ultralytics.com/modes/predict): Results boxes.xyxy/conf/cls 계약; 실제 설치된 버전은 NOT_RUN