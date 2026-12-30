# P03 — 출처·권리·자산 원장 R01

- 기준일: 2026-12-30 (KST)
- 기준: P02 main 6effadd3c80181b35b9b3f37941e9551a79c3fad
- 상태: 리서치·사전 실행 증거 게시용 / 최종 프로젝트 승인 HOLD

조회일 2026-12-30 KST. DATA/CODE/WEIGHT 별도. 이 표의 라이선스는 원문 공개 표시를 기록하며 특정 기관의 유료훈련 법적 권한 확정을 대체하지 않는다. 확인되지 않은 원본·파생 가중치·데이터 재배포 금지. 아래 공식 페이지에 공개 URL이 있으며 이번 GitHub에는 직접 링크 및 관측된 메타데이터/가중치 해시만 게시한다.

| ID | 종류 / 후보 | 공식 출처 및 버전 | 취득/해시 | 공개 권리·교육/유료·재배포 상태 |
|---|---|---|---|---|
| DAT01 | 데이터 C1/A1/S1 | [AWS VisA](https://registry.opendata.aws/visa/), [등록 yaml](https://github.com/awslabs/open-data-registry/blob/main/datasets/visa.yaml), [저자 repo](https://github.com/amazon-science/spot-diff/), VisA_20220922.tar | URL 확인, 원본 NOT_RUN/해시 미확인 | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): 상업 포함 사용/변경·공유 조건(저작자 표시 등); 데이터 권리 조건 확인, 모델/실제 유료기관 외부 권리 별도 |
| DAT02 | 데이터 C2/S2 | [KolektorSDD2 공식](https://www.vicos.si/resources/kolektorsdd2/) | URL 확인, 원본 NOT_RUN | [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), 상업 사용은 문의; 유료훈련 HOLD, 파생 공유 조건 확인 |
| DAT03 | 데이터 D1 | [Roboflow BOLTS](https://universe.roboflow.com/fastener-urest/bolts-v5qf3), v1 기존 기록 | 페이지 340 이미지/CC BY 4.0 표시; API 다운로드 원본 NOT_RUN·해시 없음 | 표시 확인, 업로더 제조 원출처/허락·실제 접근 미확인; 교육/유료 권리 HOLD |
| DAT04 | 데이터 D2 | [DeepPCB 원저자](https://github.com/tangsanli5201/DeepPCB) | 페이지 확인, 원본 NOT_RUN, commit 미고정 | repo MIT 표시, 데이터에 동일 조건 적용 여부 별도 확인 HOLD |
| DAT05 | 데이터 A2 | [MVTec AD 공식](https://www.mvtec.com/research-teaching/datasets/mvtec-ad) | URL 확인, 원본 NOT_RUN | CC BY-NC-SA; 상업 목적 사용 불가 명시, 유료훈련 HOLD/권리자 확인 |
| COD01 | 코드 C1/C2/S1/S2 | [torchvision LICENSE](https://github.com/pytorch/vision/blob/main/LICENSE), [models docs](https://docs.pytorch.org/vision/main/models), 관측 0.29.1+cu130 | C1/C2 import 성공; LRASPP 미실행 | BSD-3-Clause 코드 수정 및 재배포 조건 명시; 가중치·훈련 데이터 별도 |
| W01 | 일반 사전학습 C1/C2 | [MobileNetV3](https://docs.pytorch.org/vision/stable/models/mobilenetv3.html), [공식 checkpoint](https://download.pytorch.org/models/mobilenet_v3_small-047dcff4.pth), DEFAULT | PASS, 9.83M UI 표시, SHA256 047dcff4addef86ea5bc2eff13c9614dc11f47ab1160d0a71a25e7db994f4e1f | ImageNet pretrained, torchvision의 별도 원데이터/가중치 조건 경고; 유료 사용·파생 가중치 재배포 HOLD |
| COD02 | 코드 D1/D2 | [YOLO11](https://docs.ultralytics.com/models/yolo11), [Ultralytics 권리 안내](https://www.ultralytics.com/license), 관측 8.4.266 | D1 설치 PASS; D2 별도 실험 NOT_RUN | AGPL-3.0 또는 Enterprise; 기관·통합 코드·파생 모델의 공개/상업 조건 확인 HOLD. 유료 교육 자동 금지 또는 일률 허용 아님 |
| W02 | 일반 사전학습 D1 | [공식 YOLO11s](https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo11s.pt) | PASS, 18.4MB UI 표시, SHA256 85a76fe86dd8afe384648546b56a7a78580c7cb7b404fc595f97969322d502d5 | Ultralytics 안내에 pretrained 및 trained 모델 포함; 동일 권리 확인 후 교육/파생 공개 |
| W03 | 일반 사전학습 D2 | [YOLO11](https://docs.ultralytics.com/models/yolo11) YOLO11n | NOT_RUN, 버전/해시 미확인 | COD02 동일 확인 |
| COD03 | 코드 A1/A2 | [anomalib](https://github.com/open-edge-platform/anomalib), [PatchCore](https://anomalib.readthedocs.io/en/latest/markdown/guides/reference/models/image/patchcore.html) | 문서 조사, 설치 NOT_RUN | Apache-2.0 코드; feature backbone별 weight 별도 |
| W04 | backbone A1/A2 | PatchCore ImageNet backbone (구체 weight/버전 P03-R02 고정) | NOT_RUN | backbone 학습 데이터·가중치 권리 HOLD |
| W05 | 일반 사전학습 S1/S2 | [LRASPP](https://docs.pytorch.org/vision/master/models/lraspp.html) torchvision segmentation weights | NOT_RUN | torchvision 모델별 원데이터/weight 권리 HOLD |
| HIST01 | 기존 교육 자산 D1 | Library의 INTEGRATION_GUIDE.md, BOLTS v1 notebook, ZIP | 문서/노트북 일부 읽기, ZIP 메타데이터만, 학습 가중치 NOT_RUN | 사용자 교육 이력이며 GitHub에 원본 재배포 허용 확인 안 됨 |
| HIST02 | 기존 EXP06 | Library의 EXP06_YOLO11m_FastenerDetector_v11_Revised_Protocol.md | 문서 읽기, 원데이터/모델 취득 NOT_RUN | 원데이터·학습 weight 계보/권리 미확인 |

Colab 관련: [FAQ](https://research.google.com/colaboratory/faq.html#gpu-availability), 무료 GPU는 세션별 변동. Notebook은 사용자 Drive에 보존, 비공개 URL·계정 식별자·토큰·비밀키는 게시하지 않음. [실행 증거](P03_EXECUTION_EVIDENCE_KO.md).
