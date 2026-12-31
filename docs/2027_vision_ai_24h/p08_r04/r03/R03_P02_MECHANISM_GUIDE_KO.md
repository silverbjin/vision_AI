# R03 메커니즘·실제 CPU 실습 연결서
교육용 자체 입력. 외부 데이터·가중치 미사용. R02 수치/시뮬레이션 보존. 각 LAB은 실행 결과와 가설을 비교하기 위한 예시이며 제조 학습 결과가 아니다.
## 실행
저장소의 r03 디렉터리에서 Python 3.11 환경:
```bash
python -m pip install torch==2.7.1 torchvision==0.22.1 --index-url https://download.pytorch.org/whl/cpu
python labs/mechanism_labs.py --lab LAB06
```
Colab에서는 CPU 런타임, 동일 버전 확인 후 경로를 맞춘다. Colab 실제 실행은 NOT_RUN.
## 핵심 구조
Depthwise: groups=C_in, 채널별 커널. Pointwise: 1×1로 채널 혼합. LAB05: 2→4, k=3, 표준 72 vs 18+8=26개 (bias 제외). LAB06: 실제 MobileNetV3-Small 구조, 64×64 입력, weights=None. LAB07 Hardswish=x·clamp(x+3,0,6)/6. LAB08은 교육용 SE 유사 게이트(평균→gate→곱), 실제 모델 블록 가중치 아님. LAB12 freeze는 gradient를 막고 LAB13 BN 상태는 별개.
공식 참고: https://docs.pytorch.org/docs/stable/generated/torch.nn.Conv2d.html · https://docs.pytorch.org/vision/stable/models/generated/torchvision.models.mobilenet_v3_small.html · https://docs.pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html · https://docs.pytorch.org/vision/stable/generated/torchvision.ops.nms.html
## P01 · 무엇을 검사할 것인가? / E01
- 배경: 정책과 모델의 출력 단위를 분리한다.
- 인과: 유효 입력 → 점수 → 기준 → 제품 판정.
- 코드 핵심: `policy(score,valid=True)`.
- 관측: 0.2 / 0.5 / 0.8 / 무효의 네 출력.
- 선택 심화: 경계 0.4·0.6을 바꾸고 판정 변화 예측.
- 적용 한계: 실제 제품 판정 기준은 기관·현장 승인 필요.

## P02 · 한 제품의 사진이 두 분할에 들어가면? / E02
- 배경: 동일 제품 사진 중복이 일반화 성능을 왜곡한다.
- 인과: group ID마다 분할 소유자 하나.
- 코드 핵심: `valid_groups(rows)`.
- 관측: A train, B val, C test와 A test 추가 비교.
- 선택 심화: 동일 물체 재촬영 ID 규칙 작성.
- 적용 한계: 가상 그룹 ID이며 물리 그룹 독립성 미확인.

## P03 · 색상 채널이 뒤바뀌면? / E03
- 배경: 채널 오류는 입력 값 의미를 바꾼다.
- 인과: HWC → CHW, 순서와 차원은 별개.
- 코드 핵심: `rgb.permute(2,0,1)`.
- 관측: 첫 픽셀 [200,80,30]과 (3,1,2).
- 선택 심화: RGB↔BGR 오류 주입 후 복원.
- 적용 한계: 실제 카메라 입력 미검증.

## P04 · 이미 학습된 특징을 재사용하는 이유 / E04
- 배경: 전이학습은 특징과 분류 헤드 역할을 구분한다.
- 인과: Conv → depthwise/pointwise → feature → pooling → logits.
- 코드 핵심: `mobilenet_v3_small(weights=None,num_classes=2)`.
- 관측: 64×64 RGB → feature hook → 2 logits.
- 선택 심화: LAB03,05,07,08,12,13 비교.
- 적용 한계: 무가중치 구조 실행, 전이학습 성능 아님.

## P05 · 학습은 왜 여러 번 반복하는가? / E05
- 배경: 손실을 줄이는 것은 반복 갱신의 결과다.
- 인과: Forward → CE → backward → SGD → 새 loss.
- 코드 핵심: `loss.backward(); o.step()`.
- 관측: w 0→0.1, loss ln2→약 .598.
- 선택 심화: LAB09/10, LR 0 또는 1.2와 M10 비교.
- 적용 한계: 단일 scalar 실험; 실제 제조 학습 아님.

## P06 · 손실이 줄어도 일반화가 나쁠 수 있다 / E06
- 배경: 훈련/검증 상태 혼동은 평가를 왜곡한다.
- 인과: BN running state는 gradient와 독립.
- 코드 핵심: `bn.train(); bn(x); bn.eval()`.
- 관측: mean 0→.4, eval에서 .4 고정.
- 선택 심화: LAB11과 가상 train/val 곡선 SIM10 비교.
- 적용 한계: 곡선은 실측 epoch 결과가 아님.

## P07 · 두 설정을 동시에 바꾸면? / E07
- 배경: 한 변수를 바꾸어 원인을 추적한다.
- 인과: 기울기와 LR의 곱이 갱신량.
- 코드 핵심: `lab11(lr=.1)`.
- 관측: 동일 초기값에서 LR 변경 전후.
- 선택 심화: LR 0, .05, .2로 결과 기록.
- 적용 한계: 일반 모델 최적 LR 결론 불가.

## P08 · 체크포인트 이름이 같으면 같은 모델인가? / E08
- 배경: 파일 이름만으로 모델 동일성을 보증하지 못한다.
- 인과: state_dict 직렬화 → 구조 로드 → 출력 비교.
- 코드 핵심: `b.load_state_dict(torch.load(path,weights_only=True))`.
- 관측: 같은 입력에서 원본과 복원 출력 비교.
- 선택 심화: 클래스 맵과 전처리 계약 해시 추가.
- 적용 한계: 임시 자체 가중치만 생성, 외부 권리 미해제.

## P09 · M1의 학습 시간이 짧으면 더 좋은가? / E09
- 배경: 재학습 비교는 기준 초기화와 조건을 고정해야 한다.
- 인과: 같은 입력·초기 w에서 LR/갱신 비교.
- 코드 핵심: `lab11(lr=.1)`.
- 관측: 초기 loss 및 갱신 loss 대조.
- 선택 심화: SIM08로 여러 step 비교.
- 적용 한계: M1 제조 모델 미실행.

## P10 · 독립 test로 임계값을 고르면? / E10
- 배경: test를 보고 기준을 고르면 누수가 된다.
- 인과: validation에서 정책 고정 → test는 평가만.
- 코드 핵심: `policy(score,lo=.4,hi=.6)`.
- 관측: 0.5의 보류와 경계값 비교.
- 선택 심화: 정책 변경 이력 및 test 비접촉 설계.
- 적용 한계: 공식 W01 기준 HOLD.

## P11 · 흠집의 허용 범위를 누가 결정하는가? / E11
- 배경: 촬영 조건은 픽셀 값과 분포를 바꾼다.
- 인과: 노출·조명 영향 → 배열 → 전처리.
- 코드 핵심: `rgb.permute(2,0,1)`.
- 관측: 합성 픽셀 RGB 순서와 값 확인.
- 선택 심화: SIM18 점수 이동 가정과 조명 계획.
- 적용 한계: 실물 촬영 및 domain 성능 미실측.

## P12 · 라벨을 바꾸면 어떤 기록이 필요한가? / E12
- 배경: 라벨·클래스 맵은 숫자에 의미를 부여한다.
- 인과: 정답 1=NG → confusion counts.
- 코드 핵심: `metrics(y,p)`.
- 관측: NG positive의 TP/FN 분리.
- 선택 심화: SIM22 class swap 오류 재현.
- 적용 한계: 라벨 기준은 승인 필요.

## P13 · 직사각형 이미지를 정사각형으로 바꾸면? / E13
- 배경: 입력 크기와 값 범위가 모델 계약이다.
- 인과: Resize → float/255 → Normalize.
- 코드 핵심: `transforms.Normalize([.5]*3,[.5]*3)(y)`.
- 관측: 128/255≈.502 → 약 .00392.
- 선택 심화: LAB04 stride·padding 비교; SIM02 mean/std 변경.
- 적용 한계: 정규화 .5는 교육용, pretrained 공식 transform 별도.

## P14 · 증강으로 작은 흠집이 사라지면? / E14
- 배경: 증강 시 이미지와 결함 위치를 동기화해야 한다.
- 인과: 수평 위치 x′=width−1−x; CHW 공간축.
- 코드 핵심: `rgb.permute(2,0,1)`.
- 관측: 채널 이동과 위치 이동을 구분.
- 선택 심화: SIM12 위치 반전, 결함 보존 확인.
- 적용 한계: 실제 결함 마스크 증강 검증 아님.

## P15 · test 라벨을 바꾼 뒤 점수가 올랐다면? / E15
- 배경: v1에서도 독립 test 계약을 유지한다.
- 인과: 그룹 소유권 + 고정 test 행 비교.
- 코드 핵심: `valid_groups(rows)`.
- 관측: 그룹 중복 검출.
- 선택 심화: SIM23 ID/hash/label 변경 검사.
- 적용 한계: 원본 물리 그룹 HOLD.

## P16 · M2에서 LR도 바꾸면? / E16
- 배경: M2 개선 원인은 변경 요인을 분리해야 한다.
- 인과: 동일 조건 → 1개 요인 → 새 loss.
- 코드 핵심: `lab11(lr=.1)`.
- 관측: 동일 초기값과 변경 LR 비교.
- 선택 심화: SIM12로 증강 위치 검증, ablation 설계.
- 적용 한계: M2 실제 제조 학습 NOT_RUN.

## P17 · 정확도가 높으면 검사를 믿어도 될까? / E17
- 배경: 자동 판정 성능과 보류 비율은 서로 다른 분모다.
- 인과: TP,TN,FP,FN + REVIEW/ERROR → 지표.
- 코드 핵심: `metrics([0,0,1,1,1,0],[0,1,0,1,2,3])`.
- 관측: 자동 4/6, precision/recall .5.
- 선택 심화: 양성 자동 판정 0개이면 None 확인.
- 적용 한계: 자동 판정 조건부 recall, 전체 미검 위험 별도.

## P18 · 미검이 발생하면 어디서 원인을 찾는가? / E18
- 배경: 오류의 원인은 모델·데이터·정책 중 다를 수 있다.
- 인과: 유효성 → 점수 → 경계 → 판정.
- 코드 핵심: `policy(.5)`.
- 관측: REVIEW를 OK로 바꾸면 계약 위반.
- 선택 심화: LAB16 FN과 M15 정책 오류 대조.
- 적용 한계: 실제 오검/미검 원인 미확인.

## P19 · 합성 모델과 제조 모델을 한 순위에 놓을까? / E19
- 배경: 모델 비교는 동일한 시험 집합과 분모가 필요하다.
- 인과: 동일 test ID → 동일 양성 정의 → metric.
- 코드 핵심: `metrics(y,p)`.
- 관측: 보류 포함 coverage와 자동 recall 구분.
- 선택 심화: LAB15 분할 충돌 검증.
- 적용 한계: 합성 결과와 제조 결과 순위 통합 금지.

## P20 · 부품을 모두 탐지했으면 OK인가? / E20
- 배경: 탐지 box와 제품 합격 조건은 별도 단계다.
- 인과: IoU → 같은 클래스 NMS → 수량 규칙.
- 코드 핵심: `box_iou(boxes,boxes); nms(boxes,scores,.5)`.
- 관측: IoU 7/13, 상위 box index 0.
- 선택 심화: SIM20 Bolt/Nut 수량 및 threshold 변경.
- 적용 한계: TorchVision NMS 예제이며 YOLO11 실행 아님.

## P21 · 파일 읽기에 실패했는데 OK를 반환하면? / E21
- 배경: 입력 읽기 실패는 합격으로 변환하면 안 된다.
- 인과: valid false → ERROR, score 판단 차단.
- 코드 핵심: `policy(None,False)`.
- 관측: 오류가 ERROR임을 확인.
- 선택 심화: M18 손상된 PNG 디코딩 오류 재현.
- 적용 한계: 실제 제조 파일 검사 NOT_RUN.

## P22 · 파일 처리시간으로 웹캠 FPS를 알 수 있을까? / E22
- 배경: 추론 속도와 파이프라인 처리량은 다르다.
- 인과: 직렬 지연 합 100ms → 가상 10 FPS.
- 코드 핵심: `lab18()`.
- 관측: serial_ms와 estimated_fps 구분.
- 선택 심화: SIM21 capture 지연 변경.
- 적용 한계: 웹캠·Windows 실행 NOT_RUN.

## P23 · 검사 보고서에는 어떤 증거가 필요한가? / E23
- 배경: 보고서는 조건·분모·실패 상태를 보존해야 한다.
- 인과: 원본 결과 → 지표 → evidence → 제한.
- 코드 핵심: `metrics(y,p)`.
- 관측: 6개 표본의 분모와 coverage 기록.
- 선택 심화: LAB18 오류 로그와 결합.
- 적용 한계: 교육용 가상 데이터만.

## P24 · 팀 발표와 개인 평가를 왜 분리하는가? / E24
- 배경: 팀 시연은 개인 성취도의 대체가 아니다.
- 인과: 요구 → 구현 → 실패 주입 → 복구 → 설명.
- 코드 핵심: `policy(score,valid=True)`.
- 관측: 네 판정 경로와 계약 확인.
- 선택 심화: 팀원별 설명 및 Evidence ID 연결.
- 적용 한계: W02 공식 문항·합격 기준 HOLD.
