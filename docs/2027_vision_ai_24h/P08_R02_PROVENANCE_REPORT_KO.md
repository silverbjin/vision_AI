# P08-R02 VisA candle 원본 및 사전학습 가중치 실측 검수
기준 2026-12-30 KST, P08 R01 8bf64ad58ce6b7140de937dfa4406a5d6a23a9e1. **제조 학습 시작 조건 미충족 (HOLD).**
## 1. 출처 및 권리
- [AWS VisA 등록](https://registry.opendata.aws/visa/), [저자 README](https://github.com/amazon-science/spot-diff), [LICENSE-DATASET](https://github.com/amazon-science/spot-diff/blob/main/LICENSE-DATASET) (blob 4ea99c213c5c0c005ae4e80df8e52169d06896ec): CC BY 4.0 공개 조건 확인. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)의 출처 표시, 라이선스 링크, 변경 표시 준수. 기관 반입/클라우드 승인 확인은 별도.
- 공식 원본 URL: https://amazon-visual-anomaly.s3.us-west-2.amazonaws.com/VisA_20220922.tar. 논문: Zou, Jeong, Pemula, Zhang, Dabeer, SPot-the-Difference Self-Supervised Pre-training for Anomaly Detection and Segmentation (ECCV 2022; arXiv:2207.14315). 원본/파생 데이터는 GitHub에 게시하지 않음.
- [MobileNetV3-Small 공식 문서](https://docs.pytorch.org/vision/stable/models/generated/torchvision.models.mobilenet_v3_small.html): DEFAULT=IMAGENET1K_V1. [Torchvision model license 안내](https://github.com/pytorch/vision#pre-trained-model-license), [models 문서](https://docs.pytorch.org/vision/main/models.html)는 가중치 자체 조건 확인 책임을 명시. [ImageNet 데이터 접근 조건](https://www.image-net.org/download)은 데이터베이스에 관한 비상업 연구·교육 조건이며 해당 checkpoint의 독립 이용허락으로 확대 해석하지 않는다. Torchvision BSD 코드 조건을 가중치에 자동 적용하지 않음. 기관 유료 교육/내부 연구 학습/파생 weight 공개·private 이관 승인 범위 별도 확인 필요.
## 2. 실제 무료 Colab CPU 관측
신규 CPU 노트는 활성 세션 제한으로 연결 실패. 기존 P07 CPU 런타임에서 임시 셀 4~6 실행, 원래 P07 GitHub notebook 미수정. Python 3.13.18. HEAD UTC 2026-12-30T11:18:18.030493+00:00. 원본은 세션 임시 디스크에만 다운로드; Drive 원본 업로드 없음.
| 항목 | 관측 | 판정 |
|---|---|---|
| HEAD | HTTP 200, 1929840640 bytes, ETag 05c830591a1172938cb714895c9e0cfb-113, Last-Modified Thu, 22 Sep 2022 19:23:39 GMT | PASS |
| 원본 전체 다운로드 | 53.13s, 실제 bytes=HEAD, SHA256 `2eb8690c803ab37de0324772964100169ec8ba1fa3f7e94291c9ca673f40f362` | PASS(실측; 공급자 공식 SHA 비교는 확인 불가) |
| 2cls_highshot.csv | 공식 blob `434135f822bd8771d956838c03e417047136b508` 일치, 전체 10,821행 중 candle 1,100행 | PASS |
| 원본 이미지 대조 | 1,100/1,100; 누락 0, 중복 tar member 0 | PASS |
| 바이트 기준 중복 | SHA256 동일 이미지 그룹 0, train/test 교차 중복 그룹 0 | PASS(동일 바이트만) |
| 실제 annotation | candle/image_anno.csv 1,100행, unique path 1,100, join 1,100; normal 1,000, anomaly 100 일치. SHA256 `b36840f2ac00f2ed22718a32a14bd246ec1080a194b4b4a3bc9c7178c00328be` | PASS |
| 가중치 | 공식 URL 10306551 bytes, SHA256 `047dcff4addef86ea5bc2eff13c9614dc11f47ab1160d0a71a25e7db994f4e1f`, P03 W01 일치 | PASS(바이트 식별만, 로딩/학습 없음) |
| 가중치 사용·파생 배포 권리 | 독립 허락 근거 확보 못함 | HOLD |
## 3. 공식 분할과 물리적 그룹 구분
| 분할 | 정상 | 이상 | 합계 |
|---|---:|---:|---:|
| train | 600 | 60 | 660 |
| test | 400 | 40 | 440 |
| 전체 | 1000 | 100 | 1100 |
공식 CSV 헤더: object,split,label,image,mask. 실제 원본 annotation 헤더: image,label,mask. 원본 주석은 결함 종류를 포함하지만 제품/배치/촬영 session ID가 없다. 저자 README는 candle에 여러 물체가 한 이미지에 포함됨을 명시. 공식 train/test에는 val이 없고 공식 train 내부에서 validation을 분리해야 한다. 이미지 경로 및 파일 SHA 독립성은 물리 제품 그룹 독립성을 보증하지 않는다. 이름/일련번호/라벨/해시로 group_id를 발명하거나 test를 재분할하지 않는다. **그룹 검증 HOLD.**
## 4. 학습 및 인수
- M0/M1, 선택 M2, 독립 test, 실제 검사 엔진 NOT_RUN. GPU 학습 목표 20/15분 미측정. 기존 S0/S1 합성 실행 PASS / coverage 0 FAIL 그대로 유지. Windows 제외 NOT_RUN. BOLTS 범위 외 기존 HOLD 유지.
- [실행 재현 notebook](p08_qa/visa_provenance_colab.ipynb)은 실제 실행 코드 3개를 보존하되 실행 출력/원본/weight/개인 URL 미게시. [관측 원장](p08_qa/visa_provenance_observed.json)은 실제 UI 출력의 구조화 전사 및 분할/주석 계산 결과.
- P05 및 P08 최종 인수 HOLD. 새 Colab runtime 세션 제한은 추가 운영 이슈이나, 그룹·rights 선행 조건 미충족이 학습 중단의 본질적 원인.
## 5. 재개 조건
1. VisA 저자/공급자의 공식 제품 또는 촬영 그룹 매핑 또는 독립성 명시 확인(그룹 수준, train/test 간 동일 물체 촬영 여부). 공개 자료에 없는 경우 [문의 초안](P08_R02_APPROVAL_REQUEST_KO.md) 발송 승인 후 질의.
2. 정확한 weight SHA에 대한 기관 사용/연구·유료 교육 및 파생 checkpoint 권리 확인; 명시적 승인 없는 재배포 금지. 대체 weights=None 전층학습 또는 이미지 단위 벤치마크는 기존 M0/M1 기준의 변경이므로 별도 사용자 승인 필요.
3. 승인된 group_id 매핑과 근거로 공식 train의 train/val을 group-disjoint하게 분리하고 공식 test 440행 고정. group 누수/해시/양 클래스 검증. 기관 외부 데이터·Colab 정책 승인 기록.
4. 무료 GPU 확보 이후만 P05 actual_colab 실행. val로 threshold/모델 freeze, test 독립 평가, 원시 시간 및 검사 예외, coverage 기록. 기존 기준 유지.
