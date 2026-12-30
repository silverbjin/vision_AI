# P03 — 기술·데이터셋 조사 R01

- 기준일: 2026-12-30 (KST)
- 기준: P02 main 6effadd3c80181b35b9b3f37941e9551a79c3fad
- 상태: 리서치·사전 실행 증거 게시용 / 최종 프로젝트 승인 HOLD

## 후보 프로파일
수량은 원저자/공식 페이지 명시 또는 기존 기록이며 이번 원본 파일 실측 아님. 원본 다운로드·라벨 육안 점검·해시 미수행. 주력용 실제 제조 현장 이미지의 취득 및 검증은 여전히 G1 HOLD.

| ID | 유형 / 데이터·모델 | 데이터 출처·형식 / 수량 | 전이학습 및 출력 | 실제 실물·한계 |
|---|---|---|---|---|
| C1 | 분류 / VisA + MobileNetV3-Small | AWS/저자, 12 객체 종류 10,821장(정상 9,621, 이상 1,200), 이미지/마스크 및 2-class 분할; candle 우선 후보, PCB 대안 | ImageNet 초기 가중치, classifier 2출력 교체, BCE/CE 중 하나 고정, M0/M1 한 인자 변경; OK/NG 점수 | 양초의 외관 정상/손상 샘플, 고정 ROI/조명; 실제 공장 촬영 여부와 웹캠 도메인 차이 샘플 확인 |
| C2 | 분류 / KSDD2 + MobileNetV3-Small | Kolektor 생산품 실제 영상, 양성 356장, 약 230×630, 공식 train 양성 246/음성 2,085; mask에서 이미지 라벨 생성 | C1과 같은 classifier, 클래스 불균형·제품 단위 평가 | 특수 표면/광학계 재현 어려움, NC 권리 HOLD |
| D1 | 탐지 / BOLTS v1 + YOLO11s (기존) | Roboflow 공개 페이지 340장; 기존 기록 6 bbox 클래스·1 중복 제거·285/28/26, 제조 현장 촬영 계보 미확인 | COCO 초기 YOLO11s → 6클래스 fine-tune, mAP 및 위치·개수 출력; 제품 기준은 별도 정의 | 볼트·너트·와셔·나사·스프링와셔, 정해진 키트 구성 누락/오종/과다 NG; 균열 탐지 데이터가 아님 |
| D2 | 탐지 / DeepPCB + YOLO11n | 1,500 정렬 pair, 6 bbox 결함, 1,000 train/500 test; 실제 이미지에 인위적 결함 추가 | tested image bbox 변환·detector 전이; template 비교는 별도 심화 | PCB 안테나/패턴 광학 검사, 일반 웹캠 해상도/배율 제약, 데이터 권리 분리 |
| A1 | 이상탐지 / VisA + anomalib PatchCore | C1과 동일 원본, 공식 1-class 정상 학습 / 정상·이상 test, mask | ImageNet backbone feature memory bank fit, coreset 비율/threshold 조정 후 재적합; anomaly map | candle/PCB; 정상-only 학습과 사후 threshold, 실측 메모리 및 학습 정의 추가 확인 |
| A2 | 이상탐지 / MVTec AD + PatchCore | 원저자, 5,000장 이상/15 범주, 정상 train 및 정상·불량 test와 pixel mask | A1과 동일, image AUROC·pixel AUROC/PRO | 다수 물체/재질, 카메라 정상 조건 맞춤; NC 권리 HOLD |
| S1 | 세그멘테이션 / VisA + torchvision LRASPP-MobileNetV3 | C1과 동일, anomaly mask를 binary로 사용, 정상 mask=0 | 공개 segmentation backbone/model, 출력 2채널 변경, CE/Dice, IoU/Dice·면적/제품 판정 | candle/PCB의 위치·면적, 마스크 transform 일치, 실제 카메라 검증 필요 |
| S2 | 세그멘테이션 / KSDD2 + LRASPP-MobileNetV3 | C2와 동일 production item/mask | 정상/결함 픽셀, scale 보전, 2채널 fine-tune | 미세 결함 및 클래스 불균형, NC 권리 HOLD |

## 비교 원리
분류=제품 또는 ROI 전체 클래스, 탐지=bbox 위치·종류·개수, 이상탐지=정상 특성 대비 점수/맵, 세그멘테이션=픽셀 영역. 각각 F1, mAP, AUROC, IoU/Dice를 사용하되 서로 단위가 다른 수치를 순위화하지 않는다. 제품 공통 TP/FP/FN/TN과 미검/오검을 별도 집계. 판정 단위와 threshold는 validation에서 확정한 후 test 잠금. 제조 영상은 촬영 세션·동일 실물·생산 lot 그룹을 분리하고 이미지/근접 중복을 조사. VisA의 공식 2-class 분할을 출발점으로 쓰되 그룹 정보 없으면 중복 증거 불충분 명시. BOLTS의 과거 sealed test는 재학습·튜닝에 사용 금지.

## 기존 자산 조사
승인된 GitHub와 Library의 관련 자산을 탐색. Library의 기존 BOLTS notebook, INTEGRATION_GUIDE.md, G3 integration ZIP 메타데이터, EXP06 FastenerDetector 프로토콜 확인. 이전의 7클래스 EXP06은 583장(기록: train 306/val 99/test 157/quarantine 21), 제조 도메인/권리 및 원본 접근 재검증 필요; 독립 9번째 조합으로 중복 산정하지 않음. 기존 BOLTS 6클래스와 EXP06 7클래스는 다른 계보이므로 혼합 금지. 과거 실행 결과는 [증거](P03_EXECUTION_EVIDENCE_KO.md). ZIP 내부/가중치 원본 미확보. 공식 Roboflow source는 접근 확인하였으나 원본 다운로드·사용 권한 제공 필요. 신규 VisA 등과 동일 기준 적용.

## 실물/장비 검토(구매 전 계획)
| 항목 | 우선 확보 | 비용 |
|---|---|---|
| USB webcam, Windows NVIDIA PC, 고정대 | 기존 재고 확인, 640×480 입력, 거리·초점·노출 고정 | 기존 재고/실제 가격 미확인 |
| 무향 양초/정상·손상 실물, 무광 배경 | 기존 실물 우선; 손상 예는 공장 불량과 구별 | 견적 미확인 |
| 볼트·너트·와셔·나사, 흰/무광 받침, LED 확산광 | 기존 공구·부품함 우선, 팀별 구성품 1세트 제안 | 견적 미확인 |
| PCB 대안 | 기존 폐 PCB·비통전 보드/필요 시 매크로 렌즈 | 가격 및 광학 요구 미확인 |

비용은 실물 규격/수량/교육 인원·기존 재고를 확보 후 링크·견적일과 함께 검토. 승인 없는 구매 없음. 기존·신규 원장 [별도](P03_SOURCE_LICENSE_LEDGER_KO.md).
