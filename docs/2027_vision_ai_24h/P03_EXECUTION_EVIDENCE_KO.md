# P03 — 실행 검증 증거 R01

- 기준일: 2026-12-30 (KST)
- 기준: P02 main 6effadd3c80181b35b9b3f37941e9551a79c3fad
- 상태: 리서치·사전 실행 증거 게시용 / 최종 프로젝트 승인 HOLD

## 신규 실측(2026-12-30 KST)
사용자가 승인한 무료 T4 선택(프리미엄 GPU 비활성, 유료 결제 없음), Google Compute Engine GPU backend 실제 연결. Drive에 독립 노트북 Vision_AI_P03_GPU_Preflight.ipynb 생성, 아래 코드를 셀에 입력해 실행, 출력 확인 및 GPU 연결 해제/런타임 삭제 완료. Notebook은 저장됨 표시 확인. 광학 데이터, 일반 사전학습 가중치 외 제조 특화 모델, 실제 제조 데이터 학습은 이 실행에서 사용하지 않음.

| RUN-ID | 항목 | 결과 | 증거 |
|---|---|---|---|
| PRE-01 | 무료 Colab T4 연결 / torch CUDA | PASS | Python 3.13.18, torch 2.14.1+cu130, torchvision 0.29.1+cu130, CUDA True, Tesla T4. VRAM/driver 미측정 |
| PRE-02 | C1 MobileNetV3-Small DEFAULT 가중치 다운로드·로드 | PASS | 9.83M 표시, 12초 셀 전체, SHA256 아래; CPU eval 모델 생성, GPU 분류 추론 자체 NOT_RUN |
| PRE-03 | D1 YOLO11s generic weight 다운로드·GPU 추론 | PASS | ultralytics 8.4.266; 공식 asset v8.4.0; 18.4MB, 다운로드 UI 0.6s; 640×480 0 배열 1장, shape (480,640), detections 0. latency/FPS나 실제 판정은 NOT_RUN |
| PRE-04 | Windows 접근/허용 명령 사전 점검 | FAIL (접근 단계) | 연결 Windows 장치 발견, allowed_commands 및 file_ops.paths 비어 있음; nvidia-smi 요청 command_not_allowed. GPU/드라이버 파일·USB 카메라 검증 자체 NOT_RUN. 기기 정보 비공개 |
| R01 | C1/D1 제조 원본 다운로드·원본 hash 및 취득 샘플 | NOT_RUN | 공개 URL만 조사. BOLTS 이전 키트 원본/키와 VisA bulk tar 샘플 미확보; 권한/전송 계획 필요 |
| R02 | C1/D1 실제 이미지·라벨·split 누수 검증 | NOT_RUN | 샘플 원본 부재 |
| R03-M0 | C1/D1 무료 Colab 초기 학습 ≤20분 | NOT_RUN | 원본/분할 및 체크포인트 미확보; GPU 연결/가중치 로드는 학습 아님 |
| R03-M1 | C1/D1 재학습 ≤15분 | NOT_RUN | 동일 split, 변수 1개 통제 시험 필요 |
| R04 | C1/D1 Windows GPU 파일 추론 및 CPU 대체 | NOT_RUN | PRE-04 권한 차단 |
| R05 | C1/D1 USB 640×480 10FPS+ 실제 실물 | NOT_RUN | PRE-04 및 실물 확보/카메라 접근 미확인 |
| R06 | 독립 test 제품 단위 지표 | NOT_RUN | 데이터·판정 기준 미확정 |
| R07 | 설치/준비/학습/평가 시간 | NOT_RUN | 사전 셀 소요시간만 있으며 실제 수업시간 아님 |

PRE-02 실제 출력 요약 (계정·내부 경로 제거):
```text
3.13.18 ... 2.14.1+cu130 0.29.1+cu130 True Tesla T4
https://download.pytorch.org/models/mobilenet_v3_small-047dcff4.pth
100% ... 9.83M/9.83M ...
weight sha256 047dcff4addef86ea5bc2eff13c9614dc11f47ab1160d0a71a25e7db994f4e1f
PREFLIGHT COMPLETE
```
PRE-03 실제 출력 요약:
```text
https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo11s.pt
18.4MB ... 0.6s
ultralytics 8.4.266 sha256 85a76fe86dd8afe384648546b56a7a78580c7cb7b404fc595f97969322d502d5
synthetic shape (480, 640) detections 0 NOT webcam or data validation
```
재실행 코드(원래 셀을 가독성 있게 줄바꿈, 의미 동일):
```python
import sys, hashlib, torch, torchvision
from pathlib import Path
from torchvision.models import mobilenet_v3_small, MobileNet_V3_Small_Weights
print(sys.version, torch.__version__, torchvision.__version__, torch.cuda.is_available())
print(torch.cuda.get_device_name(0) if torch.cuda.is_available() else "NO CUDA")
w = MobileNet_V3_Small_Weights.DEFAULT
print(w.url)
m = mobilenet_v3_small(weights=w).eval()
p = Path(torch.hub.get_dir()) / "checkpoints" / w.url.rsplit("/", 1)[-1]
print("weight sha256", hashlib.sha256(p.read_bytes()).hexdigest())
print("PREFLIGHT COMPLETE")
```
```python
import subprocess, sys
subprocess.check_call([sys.executable, "-m", "pip", "-q", "install", "ultralytics"])
from ultralytics import YOLO
import ultralytics, numpy as np
model = YOLO("yolo11s.pt")
print("ultralytics", ultralytics.__version__, "sha256", hashlib.sha256(Path("yolo11s.pt").read_bytes()).hexdigest())
result = model.predict(np.zeros((480,640,3), dtype=np.uint8), device=0, verbose=False)
print("synthetic shape", result[0].orig_shape, "detections", len(result[0].boxes), "NOT webcam or data validation")
```
버전은 관측값이며 2027년 운영 환경의 확정 버전이 아님. 다음 검증은 실제 실행 패키지 및 체크포인트 버전 고정.

## 과거 결과(재실행·원본 검증 아님)
HIST01: Library INTEGRATION_GUIDE.md 및 BOLTS v1 YOLO11m/s notebook 기록. 원본 340장, 1중복 제거, train 285/val 28/test 26, 클래스 bolt, lockwasher, nut, other, screw, washer. other 클래스 val GT 1개로 평가 불안정. 기존 학습 후 test 지표로 혼동하지 않도록 문서에 표시된 validation/비교 기록이라는 범위 내만 인용.

| 모델 | Precision | Recall | mAP50 | mAP50–95 | T4 validation inference ms/image |
|---|---:|---:|---:|---:|---:|
| YOLO11m | .6757 | .7307 | .8026 | .6189 | 39.06 |
| YOLO11s | .6857 | .6728 | .8024 | .6129 | 17.34 |

기존 기록은 학습 가능성/재사용 후보 근거만. 학습 wall-clock, 재학습 시간, 현재 성능, Windows 실측, 웹캠 FPS로 환산 금지. 위 기록의 학습 완료 weight hash·원본·실제 notebook 전체 재실행 미확보. 기존 7클래스 EXP06 별도 기록은 D1으로 합산하지 않음.

## R02 후속 실제 검증 프로토콜
1. DAT01 공식 tar에서 candle subset 및 2-class split, DAT03 공식 취득 경로로 BOLTS v1 확보. 권리/원출처 확인, 데이터 hash, 원본/변환 manifest, 무작위 샘플 양성/음성·bbox 육안 검수, 해시/그룹 중복·클래스 빈도 기록. 비밀키는 사용자 연결 도구에서만, 로그/ GitHub 제외.
2. C1: 224 입력 모델, 고정 seed/분할, 분류 head 2개, freeze/unfreeze 정책과 batch/epoch 명시. M0, M1 하나 인자(예: LR)만 변경. D1: 640 YOLO11s transfer, 클래스 목록/데이터 yaml, M0/M1 동일 split/seed. 목표 시간 초과 시 FAIL, 모델/데이터 규모 조정은 새 프로토콜. checkpoint 및 설정/결과 SHA256, CUDA, VRAM, 준비시간/학습시간 분리.
3. Windows 허용된 실행 경로에서 nvidia-smi 및 Python/CUDA/OpenCV 버전 확인, 두 모델의 실제 파일 입력·CPU 대체·오류 상태 검사. webcam 640×480 실제 shape 확인, warmup 제외 60초 제안, frames processed / elapsed, median/p95 latency·drop·제품별 OK/NG. 정해진 목표 10 FPS 미달 FAIL; 파일/합성 입력 대체는 별도.
4. val에서 NG threshold 설정·동결, 잠긴 test로 제품 단위 TP/FP/FN/TN, precision/recall/F1, 미검률 FN/(TP+FN), 오검률 FP/(TN+FP), 분모 0 N/A. D1 bbox mAP 별도. 보고서에 장비/실물 조건·조명 변동·재현 범위·실패 사례 포함.
5. 최소 누락 정보: Windows 승인 명령/전용 작업 경로·USB 카메라 접근, BOLTS v1 원본/학습 weight 접근, 실제 출처·권리 확인, VisA 원본 취득 및 양초/부품 재고. 구매 없이 확인. P03 최종 Gate 재평가 전 P04 확정 금지.
