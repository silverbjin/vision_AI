# P05 실행 증거 R01
이번 단계 실제 Colab 런타임 실행 증거 미확보. P03 사전검증은 P05 제조 데이터 학습으로 간주하지 않는다.
| 검증 | 판정 |
|---|---|
| M0 제조 데이터 학습 및 20분 목표 | NOT_RUN |
| M1 재학습 및 15분 목표 | NOT_RUN |
| M2 선택 학습 | NOT_RUN |
| 독립 test 성능 | NOT_RUN |
| 파일/기록 프레임 검사 및 예외 테스트 | NOT_RUN |
| Windows USB 및 10 FPS | NOT_RUN (범위 제외) |
| 데이터/weight 권리 | HOLD |
실행 시 runtime GPU/버전, manifest hash, config diff, seed, checkpoint hash, 시작/종료 wall clock, val threshold, test 결과, 오류 및 처리량 원시 로그를 보존한다. 비공개 식별자·토큰 제외.


## R02 — 실제 관측 (2026-12-30 KST)
- 승인 무료 Colab: Tesla T4, Python 3.13.18, torch 2.14.1+cu130, torchvision 0.29.1+cu130. Drive 개인 노트 Vision_AI_P05_Execution_Verification.ipynb 보존; 개인 URL은 미게시.
- VisA 공식 데이터 CC BY 4.0 재확인: https://registry.opendata.aws/visa/ 및 https://github.com/amazon-science/spot-diff. 그러나 실제 원본 취득/촬영·제품 그룹 근거 및 초기 weight 개별 조건 미확정. https://docs.pytorch.org/vision/stable/models.html 의 가중치 별도 조건 경고 참조. M0/M1은 실행하지 않음.
- 권리 확인이 필요 없는 자체 생성 이미지와 weights=None의 별도 S0/S1만 실행. 224px, batch32, epoch5, AdamW, seed42, train64/val16/test16. 전체 backbone 학습으로 M0/M1 head 동결과 다름. 최초 duplicate hash assertion FAIL, 다음 UI 편집 SyntaxError FAIL, 새 셀에서 중복 생성 수정 후 성공. 합성 결과로 제조 성능 주장 금지.
- [관측 원시 출력 전사](p05_lab/instructor/SYNTHETIC_EXECUTION_LOG.txt), [동일 합성 코드](p05_lab/student/synthetic_colab.ipynb).
| 검증 항목 | 실제 관측 | 판정 |
|---|---|---|
| S0 학습 | LR .001, 2.209초, val accuracy .5 (5 epoch) | PASS 실행 |
| S1 학습 | LR .0003, 0.580초, val accuracy .5 (5 epoch) | PASS 실행 |
| 독립 합성 test | S0/S1 각각 REVIEW 16/16; coverage 0; precision/recall/F1 N/A | PASS 평가 실행 / FAIL 자동 판정 유효성 |
| 파일 검사 | 16건 0.209초, 전건 REVIEW; missing ERROR | PASS 경로·오류 / FAIL 자동 판정 유효성 |
| 경계 테스트 | OK/REVIEW/NG/NaN ERROR 기대 일치 | PASS |
| 로컬 unit tests | test_core 5건 5 PASS, 0 FAIL; Python compileall PASS | PASS (torch 미설치, 학습 아님) |
| 실제 M0/M1 및 독립 test | 원본/그룹/weight 조건 미충족 | NOT_RUN; 선행 권리·그룹 HOLD |
| 실제 M2 | 미실행 | NOT_RUN |
| BOLTS/YOLO11s 실제 | 권리/기존 학습 weight 미확정 | NOT_RUN; HOLD |
| 자체 bbox 규칙 | 정상 수량/중복 판정 로컬 테스트 | PASS |
| Windows USB·10FPS | 요청 범위 제외 | NOT_RUN |
