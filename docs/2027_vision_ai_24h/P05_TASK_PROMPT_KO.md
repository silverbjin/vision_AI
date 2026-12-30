# P05 — 실습 및 최종 프로젝트 설계 작업 지시문 R01

- 기준일: 2026-12-30 KST
- 기준: P03 main 7d213d8d7ef6630a262ab2b10188a5694de47dee, 원본 교수계획서 PDF 5쪽(재조회)
- 상태: P04 교육설계 완료안 / 기관 확인·실행 검증 및 자산 권리는 별도

## 목표 및 입력
[P04 교시별 계획](P04_SESSION_PLAN_KO.md), [NCS 추적](P04_NCS_TRACEABILITY_KO.md), [P03 범위 변경](P03_SCOPE_CHANGE_KO.md), [권리 원장](P03_SOURCE_LICENSE_LEDGER_KO.md), P01/P02. 24교시 중 실제 학습 활동을 지원하는 실습 설계 및 Colab 검증. P03-R02는 부활시키지 않으며 Windows 실측은 이번 단계 선행 요구가 아님. 사용자에게 아래 의사결정을 한꺼번에 요청 후 P05 진행.

| ID | 필수 결정 | 권장안 |
|---|---|---|
| P05-Q01 | 주력/미니 자산 확정 및 대체 | C1 VisA candle·MobileNetV3-Small, D1 BOLTS v1·YOLO11s 유지. 권리/실제 원본 미확보 시 적법한 동종 자산만 변경 승인. BOLTS 학습 weight 미확보 시 자체 bbox 규칙 예시로 미니 대체 |
| P05-Q02 | 데이터 배포 및 범위 | 권리 확인 공식 취득, 업로드/샘플 제한. v0 train/val/test 그룹 manifest, v1 train/val 개선. 원본/가중치 GitHub 재배포 금지 기본 |
| P05-Q03 | Colab 기술 스택/학습 제한 | PyTorch/torchvision, 224 입력, checkpoint 기반 비교, 무료 T4 가용 시, M0≤20/M1≤15분 목표, 실제 wall clock 측정, 실패/CPU/예비 로그 구분 |
| P05-Q04 | 검사 UI 및 입력 | 간단한 Colab notebook 검사 화면(파일/기록 프레임/결과), 공통 엔진 + Windows OpenCV USB adapter 설계, 현장 연결은 NOT_RUN 유지 |
| P05-Q05 | 학생/강사 자산 구성 및 AI 가이드 | 학생 실행 노트북/한국어 가이드, 강사 정답/예비 결과·검수 로그 분리, AI 검증 템플릿, 저작권 확인 목록 |
| P05-Q06 | Colab 검증 범위 | 권리 확인 원본으로 M0/M1 실제 실행, unit/입력·판정 테스트, M2 가능 시 실행, test 독립 평가, 파일/프레임 속도·오류 검증. 웹캠 FPS 주장 금지 |

## 일괄 작업
1. 24교시 E01~24 산출물과 실습을 매핑하고 학생/강사 자료 구조, 교시별 준비·실행·관찰·판단·제출 기준 작성.
2. 데이터 manifest·출처/권리, train/val/test 누수 및 v0/v1/M0/1/2 계보, 학습 설정/시간·체크포인트 hash 기록. 원본 권리 미확정 시 실제 원본 사용/배포 금지, 명시적인 대체 또는 HOLD.
3. 승인된 무료 Colab 실제 실행. 파일/기록 프레임 입력의 공통 검사 엔진, OK/NG/REVIEW/ERROR, 예외 처리·결과 보고서 예시. 사용자가 요구한 실물 웹캠 구현 교육 목표의 Windows 설계 가이드는 작성하되 실제 환경 검증 수행 여부는 별도 표시.
4. M0/M1 학습/재학습 목표 및 모델·제품 지표 측정, test/val 분리, 경계조건 테스트, AI 생성 코드 검수. 시간 초과/실패는 FAIL, 미실행 NOT_RUN, 대체 실습은 별도 기록.
5. P05_LAB_DESIGN_KO.md, P05_EXECUTION_EVIDENCE_KO.md, P05_DECISION_REGISTER_KO.md, P05_ASSET_MANIFEST_KO.md, P05_ACCEPTANCE_REPORT_KO.md 작성, P06_TASK_PROMPT_KO.md 인계. 실제 전체 실습 패키지 구현은 사용자 승인 범위에 한정한다.

## 완료 기준
P04 모든 교시 실습/증거와 실행 범위 추적. 권리·Colab 결과의 검증 수준을 표시하고 20/15분 또는 10FPS를 실측 없이 PASS 하지 않음. 원본 NCS 시간/서술형 평가 유지. GitHub branch/PR 및 readback. P06 공식 평가 설계 인계.
