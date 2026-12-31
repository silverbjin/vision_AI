# P08-R04 — 교육적 완성도 및 실습 재현성 강화 마스터 개발 계획

> 실행 담당자: 단계별 체크리스트를 사용하여 승인된 범위만 구현·검수한다. 구현 단계에 들어갈 때 superpowers:executing-plans 또는 사용자 승인에 따른 subagent-driven-development 절차를 적용한다. 이 문서는 계획이며 R04-A~I 구현 승인·실행 결과가 아니다.

- 기준일: 2026-12-31 KST / 과정: 비전 AI 검사 모델 구현 (2027-09-07~09, 24시간)
- 목표: R03의 교육 자산을 보존하면서 학습자가 개념·내부 메커니즘을 설명하고, 코드를 예측·실행·수정·진단하며, 동일 조건에서 검증 증거를 재현하도록 교육 품질을 개선한다.
- 아키텍처: 원천 강의·실습·Evidence 계약 → 교육 진단 → 심화 해설·시각화 → 탐구 실습·Mutation → 재현성 검증 → 강의록 반영 → 리허설 → 선별 인수. 실제 제조/기관 승인 경로는 가상·합성 교육 경로와 분리한다.
- 기술 스택: Python, PyTorch/Torchvision, Ultralytics, OpenCV, 무료 Colab, Windows 11 Native(설계/안내만), 한국어 Markdown, 편집 가능한 16:9 PPTX, 단일 오프라인 HTML/JS(표준 브라우저, 외부 CDN 없음), 학생 저장소 GitHub Actions.
- 명세: [P04 상세계획](P04_SESSION_PLAN_KO.md), [R03 결정원장](P08_R03_DECISIONS_KO.md), [템플릿 잠금](p08_r03/full/P08_R03_TEMPLATE_LOCK_KO.md), [R03 QA](p08_r03/full/P08_R03_FULL_QA_KO.md), [R02 권리·출처](P08_R02_PROVENANCE_REPORT_KO.md), [P06 조건부 검수](P06_ACCEPTANCE_REPORT_KO.md).
- 기준 PR #8 draft / 브랜치 `docs/p08-finalization-r01` / commit `f7ea7c74f1e7dd76a952c86f226e443418e404dc`. 별도 R04 브랜치 `docs/p08-r04-education-quality-r01`은 R03 기준에서 분기하며 검토 PR의 base는 R03이다. main 병합, 태그, 강사용 저장소 이관 금지(최종 조건 충족 후 별도 사용자 승인).
- **R04 계획 작성·게시와 A~I 실행은 별개**. 이번 회차는 마스터 계획 및 기준 Evidence 원장만 작성한다. 신규 배점·실습 범위·인수 기준은 권장안이며 §11 일괄 결정 후 시행한다.

## 1. R03 기준 확인 및 상태 계승

현 회차 GitHub에서 기준 commit을 고정해 직접 조회한 [원장](p08_r04/R04_BASELINE_EVIDENCE.json)을 참조한다. 43개 원본/증거 파일의 Git blob SHA, 학생 MD 24/24 첫 제목, PPTX 4/4 base64 ZIP prefix, JSON 매핑 및 증거 읽기, 기준 CI 확인. R03 보고서의 렌더·재열기·구조 검수 결과를 계승한다(이번 회차 전체 장표 원본크기 재렌더/육안 검수 및 제조 학습 재실행은 하지 않음).

| 기준 자산/검증 | 관측 및 판정 |
|---|---|
| R03 강의록 | 통합 145장(표지 1+144 본문), Day1~3 각 49장, 24교시 학생 MD, 144 slide ID·144 visual ID. R03 보고서상 별도 비공개 강사 MD 24교시 |
| R03 형식 QA | 292장 렌더/재열기, 분할 본문 144장 픽셀 동일, geometry/package findings 0. 전체 축소 컨택트 시트 + 대표 장표 개별 검토. 원본 크기 전수 육안 및 실제 투사는 미완료 |
| P07 CPU fixture | Colab 2/2 코드 셀, local fixture 일치, 로컬 단위 테스트 5/5(기존 보고). 모의 점수/합성 표본만 |
| 합성 GPU | Tesla T4 S0/S1 3.254/0.519초, LR .001/.0003, 5 epoch, val accuracy 각 .5. 실행 PASS |
| 합성 독립 test | 각각 16/16 REVIEW, 자동 판정 coverage 0, precision/recall/F1 N/A. **검사 유효성 FAIL** |
| VisA 출처/원본 | R02 보고서: candle 1,100행(공식 train 660, test 440), 원본 파일·annotation 대조 PASS, 동일 바이트 교차 중복 0. 물리 제품/촬영 그룹 독립성 근거 부족 HOLD |
| 가중치·권리 | 원본/가중치 바이트 식별 PASS와 기관 클라우드 반입/정확한 checkpoint 이용·파생 배포 승인 HOLD를 구분 |
| 제조 M0/M1/M2·독립 test·실제 검사/BOLTS | NOT_RUN, 권리·그룹 HOLD |
| P06 공식 평가 | 기관 회신, 수행준거·문항수·시간·배점·합격 기준 HOLD; W01/W02 모의 시행 NOT_RUN |
| Windows 실제 실행 / 교시 실측 | 각각 NOT_RUN(승인 제외) / 24/24 NOT_RUN |
| 기준 CI | push 2/2, PR 2/2 PASS: [R03 QA push](https://github.com/silverbjin/vision_AI/actions/runs/52830413768), [P08 push](https://github.com/silverbjin/vision_AI/actions/runs/52830414135), [R03 QA PR](https://github.com/silverbjin/vision_AI/actions/runs/52830421994), [P08 PR](https://github.com/silverbjin/vision_AI/actions/runs/52830422360) |

근거: [CPU 관측](p08_r03/full/qa/colab_cpu_rehearsal.json), [GPU 관측](p08_r03/full/qa/colab_gpu_rehearsal.json), [리허설 매핑](p08_r03/full/qa/rehearsal_matrix.json). 기존 R03 Evidence는 immutable이며, 신규 실험이 PASS라도 이전 FAIL/NOT_RUN/HOLD 기록을 덮어쓰지 않는다. 후속 상태는 새로운 run ID·승인 근거와 함께 별도 추가한다.

## 2. 글로벌 제약과 설계 계약

- 기관 고정 NCS 주제/시간 유지: N1/N2/N3/N4 교시 1/2/2/5, 비NCS 14교시, 3일×8교시, 순교육 1,200분(50분×24)+휴식 240분(10분×24). 기관 명목 24H 인정/시작·종료는 확인된 원문·기관 기준 우선.
- 소프트웨어/AI 개발자, 혼합 역량, 2~3인 팀. 기본 공통, 선택 심화 미수행 감점 없음. 개인 설명·팀 시연/산출물·AI 검증 기록은 형성평가이며 공식 시험과 구분.
- 생성형 AI는 코드·분석·디버깅·검증에 적극 활용; 공식 개인 서술시험 금지. W01/W02 각 20분은 기관 승인 전 일반 복습·피드백 슬롯(현재 R03 계획 계승), 공식 문항으로 사용 금지.
- 주력 VisA candle + MobileNetV3-Small, 비교 BOLTS + YOLO11s. 분류/탐지/이상탐지/세그멘테이션 조사 맥락 유지. 학습·재학습, 이미지 및 USB 웹캠 OK/NG(필요 시 REVIEW/ERROR), 성능평가, 간단 UI. Windows 실제 실행 검증 제외 유지.
- 무료 Colab만 사용; 제조 학습 20분 이내·재학습 15분 이내, 웹캠 640×480 기준 10 FPS는 **검증 목표**, 달성 주장 금지. GPU 미할당/데이터 문제 시 승인된 자체 합성/CPU 대체 실습, 상태 표시. 유료 서비스, 구매, 기관 반입, 권리 미확인 자산 공개·학습 금지.
- R03 145장과 49장×3은 보존. R04는 교시당 6장 기본 구조/네이비·틸 16:9 계승, 장수 조정은 별도 승인. 기관 제출용 간결 Word 원본 수정 금지. 슬라이드에는 핵심만, 상세 설명·수식 유도·코드·정답은 구분된 자료로 관리.
- 우선순위: 정확성과 검증 > 개념/인과·탐구 > 시각적 장식/장수. 기존 실행 자산의 소스 SHA가 동일하면 재사용하되, 신규 기능/변경 영향에는 별도 회귀 확인.
- 결과 표기는 PASS / FAIL / NOT_RUN / HOLD 네 가지. 단위는 검사 항목별이며 실행 성공/모델 성능/교육 효과/권리 승인 별개. R04 계획 상태는 NOT_RUN, 사용자 승인 대기는 의사결정 HOLD.
- 현재 승인된 것은 계획 작성·검토 PR 게시에 한함. 전체 수행 중 추가 질문은 프로젝트(R04) 단위로 일괄, 필요한 예외만 별도 결정. 권리·기관 공식 승인·비용·release 정책 변경은 사전 승인.

## 3. 저장 구조와 작업 의존성

학생 저장소: `silverbjin/vision_AI` (R03/R04 후보 CI). 아래 경로는 `docs/2027_vision_ai_24h/`에 상대적이다. 신규 산출물은 승인 후 생성; 계획/기준 원장 이외 현재는 미작성.

```text
P08-R04_MASTER_PLAN_KO.md                  # 이 문서
p08_r03/full/                             # 기준 원본 보존
p08_r04/
  R04_BASELINE_EVIDENCE.json               # 현재 기준 조회
  R04_DECISION_REGISTER_KO.md              # Q01~08 승인 기록(향후)
  README.md                               # 공개 후보 색인(향후)
  audit/{R04_A_EDUCATIONAL_QUALITY_AUDIT_KO.md,slide_quality_matrix.csv,improvement_backlog.json}
  student/
    lectures/{P08_R04_24_PERIODS_KO.pptx,P08_R04_DAY1_KO.pptx,P08_R04_DAY2_KO.pptx,P08_R04_DAY3_KO.pptx}
    lab_guides/{P01_LAB_KO.md,...,P24_LAB_KO.md}
    simulations/{Vision_AI_Interactive_Lab_KO_R01.html,SIMULATION_GUIDE_KO.md}
    workbooks/{AI_TUTOR_GUIDE_KO.md,MUTATION_WORKBOOK_STUDENT_KO.md}
  labs/{classification/,detection/,inspection/} # 공개 승인 synthetic fixture·notebook·tests
  experiments/{README.md,runs/<run_id>/...}     # 공개 허용 메타/집계만
  rehearsal/{period_matrix.json,R04_H_REHEARSAL_REPORT_KO.md}
  qa/{validate_r04.py,test_contracts.py,simulation_qa.json,gate_register.json,R04_I_ACCEPTANCE_KO.md}
  release_manifest.json                      # 명시 allowlist + 해시·권리·범위
```

비공개 강사용 자산: 승인된 개인 Library/비공개 작업공간에서 `R04_B_INSTRUCTOR_DEEP_LEARNING_GUIDE_KO.md`, `MUTATION_SOLUTIONS_KO.md`, 강사 교수 스크립트, 기관 공식 평가 문항·정답·기준을 별도 보존. 이전 R03 강사 MD는 보고서상 비공개이며 이번 GitHub 계획에서 내용을 재조회하거나 복사하지 않음. `silverbjin/vision_AI_Instructor`로의 이관은 최종 승인 뒤 확인된 private 권한 및 allowlist에 따라 수행한다. 비공개 자산의 존재/버전/권리 확인은 공개 원장에 내용·정답 없이 상태만 기입한다.

```mermaid
flowchart TD
 A[R04-A 진단] --> B[R04-B 강사 심화]
 A --> F0[R04-F0 합성 실패 진단]
 B --> C[R04-C 시뮬레이션]
 B --> D[R04-D 실습 계약]
 C --> D
 D --> E[R04-E Mutation·AI 튜터]
 D --> F[R04-F 실행·재현성]
 F0 --> F
 F --> G[R04-G 강의록]
 E --> G
 C --> G
 G --> H[R04-H 리허설]
 H --> I[R04-I 통합 QA]
 X[권리·그룹·기관 승인] --> F
 X --> I
 H -. 오류 환류 .-> D
```

F0은 A 직후 자체 합성 데이터 한정 독립 경로. F의 제조실험은 X 승인 전 HOLD/NOT_RUN, H는 대체 실습 리허설까지 조건부 진행. X는 외부 승인 경로이지 자동 통과 단계가 아니다. A~C, D~F, G~I 세 개발 사이클로 관리; 단계별 검수 뒤 작은 commit, 섞인 변경 금지.

## 4. 교시별 개선 매핑 (기준 session_map, 신규 SIM/M 제안)

P01~24 교시 ID/E01~24 및 R01/R03 매핑을 보존. 표의 SIM/M은 후보 연결이며 실제 교시 시간 검증 후 선택 심화로 축소 가능. 모든 시뮬레이션을 기본 교시에서 모두 실행할 필요는 없다.

| 교시 / Evidence | 기존 주제 | 개념·실습 개선 | 기본/심화 후보 |
|---|---|---|---|
| P01 / E01 | 검사 문제와 모델 선택 | 검사 단위/출력/OK·NG 비용, 분류 vs 탐지 vs 이상 vs 분할 | SIM17, 요구사항 설계 |
| P02 / E02 | v0 분할·데이터 계보 | 물리 그룹, 해시, 누수 검증 | SIM11 / M03 |
| P03 / E03 | 환경·입력 형식 | RGB/BGR, CHW, shape/dtype/range, Colab 환경 | SIM01·02 / M01 |
| P04 / E04 | 전이학습과 초기 설정 | CNN/커널·특징맵·depthwise·freeze와 가중치 권리 | SIM03·04·05·09 / M06 |
| P05 / E05 | 초기 학습과 손실 | activation/softmax/logits/cross-entropy/gradient | SIM06·07 / 기본 합성 |
| P06 / E06 | 곡선 해석과 일반화 | train/val 모드, 과적합 가설 검증 | SIM10 / M04 |
| P07 / E07 | 단일 인자 조율 | LR, Batch, Epoch 및 통제 변수 | SIM08 / M05 |
| P08 / E08 | 재학습 준비·체크포인트 | seed, state_dict, class map, freeze | SIM09 / M07 |
| P09 / E09 | M1 비교 | 동일 초기화, train/val 및 변경 인자 | SIM08·10 / M05 |
| P10 / E10 | 선택·저장 및 W01 | val 기준 고정, checkpoint+정책, 일반 복습 | SIM14 / W01 HOLD |
| P11 / E11 | 판정 기준·실물 촬영 설계 | 검사 단위·조명·정상/불량·모호 정의 | SIM18 / 가상 예시 |
| P12 / E12 | 라벨링 및 분류 | 일관 라벨, class index, 그룹 | SIM11 / M07 |
| P13 / E13 | 이미지 전처리 | resize/letterbox/normalize, 학습·추론 일치 | SIM02 / M01·02 |
| P14 / E14 | 증강과 불균형 | train-only augmentation, 결함 유지, sampling | SIM12 / 변형 비교 |
| P15 / E15 | v1 데이터 구축 | test 불변, train/val 변경 계보 및 누수 거부 | SIM11 / M03 |
| P16 / E16 | M2 데이터 개선 실험 | M1 조건 고정, v1 train/val만 변경 | SIM12·18 / 조건부 M2 |
| P17 / E17 | 혼동행렬·coverage | positive=NG, 분모·N/A·보류 별도 | SIM13·14 / M08 |
| P18 / E18 | 오검·미검 사례 분석 | 오류 유형과 가설·검증, 점수 분포 | SIM14·18 / M09 |
| P19 / E19 | 동일 test 모델 비교 | 동일 holdout/정책 기준, 실행 vs 유효성 | SIM13·14 / 비교표 |
| P20 / E20 | 객체탐지 비교 미니 | bbox·IoU·NMS·count·mAP 분리 | SIM15·16 / M10·11 |
| P21 / E21 | 공통 검사 엔진 | score→정책→status, 오류 우선 | SIM17 / M09·12 |
| P22 / E22 | 파일·카메라 입력과 사용자 화면 | RGB 변환·파일/프레임·지연 범위 | SIM17 / M01·12; Windows NOT_RUN |
| P23 / E23 | 개선 및 결과보고서 | 관측/가설/변경/새 검증, 근거 인용 | SIM18 / Evidence 보고 |
| P24 / E24 | 발표·피드백 및 W02 | 팀 결과·개별 설명·형성평가와 공식 분리 | SIM17 / W02 HOLD |

## 5. R04-A~I 단계별 작업 지시문·산출물·검수 계약

모든 단계는 시작 전 선행 단계 산출물 SHA/상태·승인 범위를 확인하고, 실행 종료 시 변경 파일 allowlist와 신규 Evidence, PASS/FAIL/NOT_RUN/HOLD, 이슈/해결/잔여 작업, commit을 기록한다. 명령은 저장소 root 기준. 아래 `validate_r04.py`와 테스트는 R04-A에서 구현할 향후 도구이며 현재 존재/실행했다고 주장하지 않는다. 단계별 실행은 아래 체크박스에 따라 진행한다. 공통 CLI 계약: `python docs/2027_vision_ai_24h/p08_r04/qa/validate_r04.py --stage A` (A~I 인자, `--strict-release`는 최종 인수 검사; 허용된 HOLD/NOT_RUN은 기록 일치만 검수하고 결과 자체를 PASS로 바꾸지 않음). 성공 exit 0, 잘못된 상태·누락·경로·권리·매핑 exit !=0.

### R04-A — 교육 품질 진단·백로그 (사이클 1)

**입력:** R03 145장, 24교시 학생 MD, source/slide/visual manifest, P04/NCS, 기존 실습. **출력:** `audit/R04_A_EDUCATIONAL_QUALITY_AUDIT_KO.md`, `audit/slide_quality_matrix.csv`, `audit/improvement_backlog.json`, `qa/validate_r04.py`, `qa/test_contracts.py`.
- [ ] 145장 실제 내용 확인(표지 1은 레이아웃·범위 검토, 본문 144에 교육 점수 적용), 각 장표에 교시/학습목표/근거/오류/수정 필요성 기록. 문서·코드·시각 대응 및 접근성/인지부하 평가.
- [ ] 9항목 가중치: 기술 정확성 15, 내부 메커니즘 15, 인과관계 15, 초심자 접근성 10, 시각화 10, 실습 연계 10, 문제해결 10, 실습 재현성 10, 평가 정렬성 5. 0~5 원점수의 가중합 Σ(weight×score/5); 0=부재/오류, 1=중대 부족, 2=부분, 3=기본, 4=충실, 5=검증된 우수. 적용 불가 항목은 이유와 분모를 명시하고 재정규화, 평가 미확인은 점수 대신 NOT_RUN. 표지 점수 제외. 권장 85점 이상 및 중대 기술오류 0(§11 승인 전 목표; 기관 점수 아님).
- [ ] 우선순위 P0 중대 오류/권리/재현 차단, P1 핵심 인과·교육/실행 결손, P2 보조 개선. 각 backlog에 issue_id, source_sha, slide_id/period, severity, observation, fix, target_file, owner_stage, acceptance, state.
- [ ] 검수 도구와 테스트 먼저 설계: `test_session_map_24x50`, `test_unique_slide_ids`, `test_gate_history_immutable`, `test_allowlist_no_private`; 잘못된 fixture 실패를 확인 후 최소 구현. 원천 provenance·상대 링크·시간·중복 ID·허용 경로 검사. 
- [ ] 검수: matrix 145/145 행, 본문 144/144 고유, 24/24 E ID, 실제 확인/미확인 구분. 모든 P0/P1에 작업 단계 매핑. `python -m unittest discover -s docs/2027_vision_ai_24h/p08_r04/qa -p 'test_*.py'`; stage A 검수, commit.
**인수:** 점수 결과를 임의 입력하지 않고 실제 근거로 작성, 진단 보고서는 개선 백로그의 기준으로만 승인. 중대 결함은 후속 수정 전 최종 인수 차단.

### R04-B — 강사용 심화 학습서 (사이클 1)

**입력:** A 진단/백로그, 기존 R03 강사본(비공개 재조회 및 버전 확인 필요), R03/P05 코드·근거. **출력:** 비공개 `R04_B_INSTRUCTOR_DEEP_LEARNING_GUIDE_KO.md`(24교시), 공개 `audit/instructor_coverage.json`(내용/정답 없음).
- [ ] 교시별 50분 목표와 사전지식·등장 배경·정의·전제·내부 동작·인과·수식 손계산·코드 행별 해설·제조 적용·한계·오개념·발문·예상 결과/실제 결과·질문 대응·기본/심화를 구성.
- [ ] CNN/conv/pooling/receptive field, MobileNetV3 depthwise·SE/h-swish 등은 실제 해당 구조/코드 확인, 분류 logits/softmax/CE, autograd/optim/scheduler, freeze/BN/eval, data leakage·augmentation·domain shift, YOLO bbox/IoU/NMS/mAP, 지표·Coverage·error를 설명. 실제 구현하지 않은 구조는 개념 사례 표시.
- [ ] 초급(손계산/시각)→중급(코드/실험)→고급(한계/설계)을 분리. 코드·수치·수식의 출처 및 버전/가상 여부 명시.
- [ ] 검수: 24교시/24 E ID, 최소 1개 인과·코드 예시·개별 발문 및 한계/대체 활동, 공식 시험 해설 제외. `instructor_coverage.json`에는 period, coverage_flags, evidence_ref, rights_status, review_status만 저장. stage B 검수; 공개 후보만 commit, 비공개 자료 보관 확인.
**인수:** 강사용 본문의 실제 기술 오류·혼동되는 주장 0개 미해결, 예시/실험이 원천과 일치; 강사용 저장소에 아직 이관하지 않음.

### R04-C — 인터랙티브 시각화 18개 (사이클 1)

**입력:** B 핵심 주제/인과, A 결손. **출력:** `student/simulations/Vision_AI_Interactive_Lab_KO_R01.html`, `SIMULATION_GUIDE_KO.md`, `qa/simulation_qa.json`.
- [ ] 표준 함수 계약: 각 SIM에 입력/검증/계산/렌더 분리. `simulate(id, params)` → 수치 결과 + 상태/메시지, 동일 입력은 동일 결과(난수는 seed), 입력 경계/NaN 검증. 계산 결과와 모델/가상 시각 구분.
- [ ] SIM01 텐서 RGB/CHW, 02 resize/normalize, 03 kernel/stride, 04 pooling, 05 depthwise+pointwise, 06 activation/기울기, 07 loss, 08 GD, 09 freeze, 10 과적합, 11 group split, 12 augmentation, 13 confusion matrix, 14 OK/NG/REVIEW threshold, 15 IoU, 16 NMS, 17 검사 흐름, 18 domain shift. SIM10/18은 원리/가상 예시임을 표시하고 실제 모델 성능으로 주장 금지.
- [ ] 기능: 단일 offline HTML, 외부 CDN/요청 0, 한국어 초/중/고급, 단계별 안내·실험 의도·수식/코드 행 동기화·예측→관측→해석, 개별/전체 초기화, 실험기록 JSON 내보내기. 강의자/학생 역할 별 정답은 분리(공식 평가 내용 미포함).
- [ ] 계산 테스트: 작은 고정 convolution 결과, identical/disjoint IoU 1/0(퇴화 box 오류), NMS 동점 deterministic 규칙, GD L(x)=x²에서 x₀=4 η=.5 1회 후 x=0, 동일 그룹 교차 거부, threshold 경계·분모 0→N/A, ERROR 별도. 경계/잘못된 입력을 먼저 실패 확인 후 구현.
- [ ] 실제 브라우저 오프라인 검수: 18/18 조작·초기화·기록 export, network 요청 0, 오류 콘솔 0(검수 환경/브라우저/버전 기록), 키보드 탐색/화면 가독성. 모델 계산과 브라우저 별도 PASS/FAIL/NOT_RUN. stage C 검수; commit.
**인수:** 18개 모델·실제 브라우저 기능 전부 PASS 및 가상/실제 구분, 승인된 자체 시각만 사용. 지정되지 않은 실물 자료는 사용 금지.

### R04-D — 탐구형 실습 및 코드 정합 (사이클 2)

**입력:** A~C, P05/P07 notebook/core/train/CPU workbook, session_map. **출력:** `student/lab_guides/P01_LAB_KO.md`~`P24_LAB_KO.md`, `labs/{classification,detection,inspection}/README.md`, 필요한 신규 공개 notebook/fixture/test만.
- [ ] 24교시 활동을 MANUAL/CPU/COLAB/GPU/ASSESS로 매핑. 기존 실습이 있는 교시는 중복 구현 금지, 원천 링크 및 실행 SHA 고정. 비코딩 교시는 예측·해석·판정표/보고서/개별설명 활동으로 구성.
- [ ] LAB 표준: 목적, 사전지식·환경, 예상 결과, 복사 가능한 단계별 명령, 코드 설계 의도, 실제 결과 확인, 변경 변수, 오류 재현, 복구, AI 질문와 검증, E ID 제출, 기본/선택 심화. 정상 경로 + GPU/다운로드 실패 대체 경로 분리.
- [ ] Level 1 실행→2 수정→3 진단→4 설계로 구성; 기본은 50분 내, 심화 별도. notebook 첫 셀 source SHA/환경 확인, fixture/run path 및 재실행 절차 기록; 숨은 절대경로/개인 Drive/API key 없음.
- [ ] 테스트: 초기 무료 Colab CPU 또는 GPU, 승인된 로컬 Linux CPU에서 설치→Run all→결과 파일 확인; 누락/오염/손상 파일, 중복 split, class map/shape 오류 검증. 변경 코드에 회귀 시험, 변하지 않은 원천은 기존 증거 재사용(새 시험 아님).
- [ ] 검수: P01~24 실행/활동 경로 및 E ID 24/24, 문서 링크/명령 정확, 승인 범위에서 실행 가능한 대표 실습 전체 PASS, 미승인 제조/Windows NOT_RUN, 장애 대체 경로 검증. stage D 검수; commit.
**인수:** 학생이 환경부터 독립적으로 실행 가능한 안내, 예상/실측/미실행 분리, 기존 P05/P07 코드 임의 변경 금지.

### R04-E — AI 튜터 및 Mutation 워크북 (사이클 2)

**입력:** D 실습 계약/C simulator. **출력:** `student/workbooks/AI_TUTOR_GUIDE_KO.md`, `MUTATION_WORKBOOK_STUDENT_KO.md`, `labs/**/tests/test_mutation_*.py`(정답을 드러내지 않는 공개 검증만), 비공개 `MUTATION_SOLUTIONS_KO.md`.
- [ ] M01 RGB/BGR, M02 normalize 제거, M03 group 누수 삽입, M04 model.eval() 제거(상태 의존 모델에서), M05 LR 과대(단순 수학 또는 명시 모델), M06 freeze 변경, M07 class map 뒤바꿈, M08 threshold 변경, M09 REVIEW→OK 오처리, M10 IoU threshold, M11 NMS, M12 손상 이미지. 기존 코드의 복사/fixture 또는 테스트용 override로만 변이하고 원본 불변.
- [ ] 각 문제 expected abnormal signal/검출 테스트/복구 조건/설계 의도·개별 설명/질문을 정의. 실패를 강제 가정하지 말고 발생 조건을 재현한다. 정상 baseline PASS→mutant 예상 FAIL 또는 관찰가능 차이→복구 PASS. 12/12 검수 evidence ID.
- [ ] 2단계 힌트 AI 튜터: 처음 정답 제시 금지→개념 힌트→구체 진단 힌트→최종 솔루션/코드 설명→유사 변형 문제. 실제 실행 결과/추론을 구분하고 AI 출력 자체를 근거로 사용하지 않음.
- [ ] 학생본은 문제·힌트·실행·제출 기준·공개 검증만. 강사본은 정답/행별 해설/검증 증거 비공개. 공식 시험 AI 금지, 팀 프로젝트 허용/검증 기록. stage E 검수; commit.
**인수:** 12개 모두 baseline/변이/복구 관측되며 기능 PASS와 의도적인 mutant FAIL 구분. 정답/시험 유출 0.

### R04-F — 모델 실험·재현성 (사이클 2; F0은 A 이후 독립 가능)

**입력:** R03 GPU·CPU Evidence, D 실습 계약, 승인된 자체 합성 fixture; 제조 경로는 권리·그룹·기관 승인. **출력:** `experiments/README.md`, `experiments/R04_F_SYNTHETIC_FAILURE_ANALYSIS_KO.md`, `experiments/runs/<run_id>/run_manifest.json` 및 허용 증거, `qa/gate_register.json`.
- [ ] F0: R03 S0/S1 실패 다시 고정. 데이터/라벨 시각 확인, train/val/test 전처리 일치, train accuracy 대 val, class별 logits/probability 분포/집중, BatchNorm·Train/Eval 모드, val-only 임계값 선택 진단. 각 가설에 통제 실험 1개 및 예상/관측/결론 작성. loss 감소 자체를 성능 성공으로 판단 금지.
- [ ] F0 실험 절차: 동일 seed·초기 checkpoint·split·config·package version 기록, 한 변수씩 변경, 가능 시 승인 무료 Colab에서 반복 2회 이상(허용 오차와 분산은 승인 전 제안값 명시). 이전 독립 test를 튜닝에 사용하지 말 것; 추가 튜닝 시 별도 holdout 사전 고정. 실험 실패/대체도 모두 남김. CPU/GPU 환경별 수치 동등성/허용오차 기록, bitwise 동일 보장하지 않음.
- [ ] F0 품질 기준(권장): classifier나 정책 성능의 성공 기준은 val과 독립 holdout을 사용하기 전 문서로 고정, min coverage·미검출/과검출·recall과 REVIEW/ERROR 처리 기준 승인. 현재 coverage 0에서 precision/recall/F1=N/A 유지. 임계값을 test에 맞춰 변경하거나 REVIEW를 OK로 치환해서 PASS 만들지 않음.
- [ ] F1 제조 승인 gate: R02의 provider 물리 grouping 근거, 기관 외부 데이터/무료 Colab 이용 승인, 정확한 weight SHA 및 이용·파생 공개/비공개 권리 확인. BOLTS도 별개 데이터/가중치 권리 검수. 절차와 증빙을 작성하되 외부 질의 발송/반입/다운로드 재실행/학습/배포는 필요한 승인 전 금지. 확인 불가면 HOLD.
- [ ] F2 승인 후에만 공식 train 내부 group-disjoint train/val 분리, 공식 test 440행 고정; 데이터/label/hash/group/split 무결성 검수. M0 초기학습·M1 LR 단일 변수 비교, M2는 M1 설정 유지/v1 train·val만 변경(가능 시). model/threshold val에서 선택·freeze 후 독립 test 평가. actual file 검사/손상 이미지 오류 처리와 BOLTS 미니 비교. 기존 설계 변경은 별도 승인.
- [ ] F3 성능 평가: NG positive 혼동행렬, 조건부 precision/recall/F1/coverage, 전체 누락/보류·오류를 별도 계수, 분모 0은 null/N/A. BOLTS mAP 정의(IoU 범위/클래스)와 수량 판정 성능 분리. 실제 학습 시간·재학습 시간은 준비/다운로드와 구간 분리; Windows 실제 FPS 미실측. 실패 시 원인 교정→새 run ID 재검증.
- [ ] F4 검수: L0 정적/L1 환경/L2 unit/L3 integrated/L4 재현/L5 검사 유효성/L6 교육 운영 각 독립 상태. `test_zero_coverage_na`, `test_frozen_test_no_leak`, `test_error_never_ok`, run_manifest/허용된 로그·출처·검수. stage F 실행 가능한 범위 검수; commit.
**인수:** 실행 PASS만으로 L5/P05/HOLD 해제 금지. 합성 FAIL 진단·재실행은 증거 확보 자체로 조건부 인정, 검사 효용 PASS는 별도. 실제 제조 모델 평가 목표/권리 승인 미충족 시 최종 인수 HOLD.

### R04-G — 강의록 교육 품질 개선 (사이클 3)

**입력:** A backlog, B~F 검수 증거, 승인 템플릿. **출력:** 4개 R04 PPTX, `student/lectures/slide_manifest.json`, `visual_ledger.json`, `lecture_content.json`, 재현 가능한 builder, `qa/slide_delta.json`.
- [ ] R03을 복사하지 않고 기준 매핑을 참조해 변경 필요한 장표만 재저작. S01 문제/예측, S02 정의, S03 내부 동작/인과, S04 코드, S05 탐구 실습, S06 검증/해석/E ID. 기본 자료는 6장/교시, 선택 심화는 B/C/D/E에 연결.
- [ ] 기술 정확성·가시성/가독성에 초점; 사진·외부 이미지 사용 시 권리/출처 확인, 자체 편집 가능한 도식·표·차트 우선. 실제/합성/가상/미실행 표시 일치. R03 기존 합성 수치와 새로운 run 결과 출처 구분; 기관/제조 placeholder 유지.
- [ ] 모든 변경 장표에 old/new ID, source SHA, issue_id, 변경 이유, 시각/코드/증거 링크, 검수. 예상 장수/일차 mapping 145/49×3, 16:9, 제목/설명 길이·폰트·레이아웃·노트 검수. full-size 전수 145+3 일차 표지(분할 중복 본문은 픽셀 동일 확인 시 재사용) + 292장 전체 렌더/재열기/패키지/geometry; 불일치면 분할도 실제 검토. 기관 제출용 간결안 무수정.
- [ ] stage G 검수: R03 원본 SHA 불변, A P0/P1 해결 혹은 공개 차단, 24×6 ID·수치·내용 교차, 코드/시각/출처 연결, 필요 시 수정 후 재렌더; commit.
**인수:** 승인 장수와 정확한 매핑/가독성·권리·수치, 중대 오류 0, A 품질 기준 재평가 결과 근거 공개. 장수 확대 및 실물 사진은 승인 없이는 없음.

### R04-H — 24교시 리허설·형성평가 검증 (사이클 3)

**입력:** G 강의본, D/E 실습, F 실행 증거, P04·기관 정책. **출력:** `rehearsal/period_matrix.json`, `R04_H_REHEARSAL_REPORT_KO.md`, 공개 형성평가 rubric(기관 공식과 구분).
- [ ] 기본 50분/교시: 문제·예측 5, 개념 10, 시연 5, 실습/수정 20, 해석 5, 형성/여유 5는 실습형 제안; 원 P04/교시별 배정과 충돌 시 기존 시간 우선. P10/P24의 기관 미확정 20분은 복습/피드백으로 분리. 24×50 고정.
- [ ] 모든 교시 실제 명령/예측/관측/오류 복구/가이드 사용/시작·종료/여유/팀 수행 기록. 무료 Colab 실제 대표 실습 전체(권리 가능한 범위), GPU 미할당 CPU 대체. 강사 실측과 초심자 표본 실측 분리, 인원/조건·한계 표시. 학습자가 없으면 learner-time NOT_RUN.
- [ ] 측정은 실습 실행시간과 실제 교수시간을 구분. 시간 초과는 기본 과제 축소/심화 이동 후 영향 교시 재리허설. Windows 실측 제외; 기관 공식 시험 모의 시행은 회신 전 NOT_RUN.
- [ ] 형성평가 제안: 개념·구현·실험 설계·오류 진단·결과 검증 각 20점. 공통 기본 수행 기준, 심화 별 피드백, 2~3인 팀 결과/시연/개인 설명·AI 기록. 기관 공식 배점/합격 기준 아님. 재평가는 기관 규정 범위.
- [ ] stage H 검수: 24/24 기록, 각 50분 내 기본 완료(실측 없으면 NOT_RUN, 시간이 넘으면 FAIL), 모든 승인된 기본 실습 결과, W01/W02는 승인 상태 표시, 초심자 결과 별도. commit.
**인수:** 24교시 실측 및 교육목표 확인이 최종 조건이며 대체 실습만으로 제조 경로 인수 금지.

### R04-I — 통합 QA, 사용자 인수, 선별 이관 (사이클 3)

**입력:** A~H 보고서/원천·바이너리/권리·기관·실행 승인. **출력:** `qa/R04_I_ACCEPTANCE_KO.md`, `qa/gate_register.json`, `release_manifest.json`, 학생 후보 PR·CI 링크, 비공개 강사 이관 목록(실제 이관은 승인 뒤).
- [ ] 원천 대비 SHA/path/evidence/권리/변경 이력 및 전체 학생 공개 후보 allowlist 검증. GitHub 학생 CI: stage 검수·정적/단위 테스트/manifest/정답·비밀 누출 검사. CI에는 합성 fixture와 공개 허용 코드만, 모델 학습/데이터 취득/기관 평가 수행 증거로 대체하지 않음.
- [ ] 권장 최종 목표: A 145/145 진단, 중대 오류 0, B 24/24, C 18/18 모델·브라우저, D 기본 승인 실습 전부 PASS, E 12/12 재현, F L5 사전 합의 검사 유효성 및 제조 권리/실측 성능, G 145/49×3 및 렌더 전수, H 24/24 실측·평가, 기관 회신, 공개 위반 0. Windows 실측만 승인 제외.
- [ ] `python docs/2027_vision_ai_24h/p08_r04/qa/validate_r04.py --stage I --strict-release`는 필수 gate가 하나라도 FAIL/NOT_RUN/HOLD면 nonzero. 조건부 후보 정적 CI는 기록의 정확성 검수에 한해 PASS 가능; 실행/교육/권리 승인과 다름.
- [ ] 사용자 검토용 보고서(기술·교육·실행·권리·기관 상태별 표), GitHub PR head 재조회 및 remote hash/CI 확인, 신규 미검증 변경 0. 인수 요청은 승인 여부를 명시 질문한다.
- [ ] 모든 필수 조건 충족 **그리고 사용자 최종 승인** 뒤에만 stacked PR 병합 순서·태그·강사 저장소 선별 이관 수행. 기존 PR #8과 main에 이번 회차 병합 금지. 강사 저장소 private 권한·배포 범위·해시 확인. 기존 FAIL/NOT_RUN/HOLD 이력 삭제 금지.
**인수:** 부분 조건부 완료와 전체 인수를 명확 구분, 불충족 시 draft·HOLD 유지.

## 6. 검수 수준 및 실험 Evidence 계약

| Level | 기준 | Pass 의미 |
|---|---|---|
| L0 | 문법/정적/출처/구조 | 문서·코드 계약 적합 |
| L1 | 설치/import/환경 | 명시 환경에서 실행 준비 |
| L2 | 기능별 unit | 정상/경계/오류 케이스 |
| L3 | 통합 실행 | 파이프라인 종료 및 결과 파일 확인 |
| L4 | 재현 | 독립 fresh-run 비교, seed/버전/허용오차/차이 기록 |
| L5 | 유효성 | 사전 고정된 제조 검사/합성 별 성능 기준 충족 |
| L6 | 교육 운영 | 실제 소요시간/기본 활동/학습목표·형성평가 근거 |

R03 CPU/GPU 실행 L3 증거가 존재, GPU 모델 검사 L5 FAIL, 제조 L3~L5 NOT_RUN, 교시 L6 NOT_RUN. 이 레벨은 계획용 분류이며 기존 보고서의 검수 상태를 덮어쓰지 않는다.

run_id는 `R04-<stage>-<scope>-<YYYYMMDD>-<sequence>`, scope SYNTHETIC/CPU_FIXTURE/MANUFACTURING/CLASSROOM 등. `run_manifest.json` 필수: run_id, stage, period/evidence_id, source_commit, asset_sha256, date/timezone, environment/versions, command/notebook cell IDs, data provenance+license+permission reference, group/split hash, seed/initial hash, config, input/output artifact path+hash, measured_seconds+measurement_scope, expected_result, observed_result, criteria_id/version, execution_status, effectiveness_status, rights_status, reviewer, defect/limitations, supersedes_run_id(새로운 증거로만 연결), public_candidate. 수행 전 예상과 실제 관측을 별도 필드로 기록하고 민감 정보는 분리한다. 없거나 미실행한 수치는 null 및 사유, 0으로 임의 대체 금지.

실험 폴더(승인된 공개 파일만):
```text
runs/<run_id>/
  run_manifest.json
  config.json
  environment.json
  dataset_manifest.json          # 실제 원본 목록은 권리/개인정보 별도 승인
  split_manifest.json            # 공개는 자체 fixture 또는 집계/해시
  training_history.csv
  validation_predictions.csv     # 실제 점수/경로는 승인된 경우에만 공개
  threshold_policy.json
  test_predictions.csv
  metrics.json
  error_analysis.md
  execution_log.txt              # 비밀·개인 경로 제거 후 게시
```
원본 evidence 원장/이미지/실물·가중치/개인계정·토큰/시험 정답은 비공개 보관 또는 미취득. GitHub에 메타·공개 승인된 합성 데이터/집계/해시만 게시. 공개 허용 목록의 파일별 SHA-256·Git blob SHA(게시 후), 자산 종류·license/provenance·권리 증빙·scope·review_status·공개 여부·사유 기록. 불명확 권리는 개별 HOLD 후 제외. 기존 증거 재사용: 원본 입력/코드/config 해시가 동일하고 적용 환경/범위가 적합할 때 기존 run ID 참조. 수정 시 영향 범위 회귀검수. 신규 실행하지 않은 경우 기존 PASS를 신규 PASS로 복제 금지.

## 7. 모델 평가 및 오류 진단 주의

- R03에서 S0/S1 loss 감소에도 val 0.5, test coverage 0. 실패 원인은 아직 확인 불가. 과적합/분포·전처리/BN 모드/점수·threshold 선택 등 경쟁 가설, 각각 대조 실험 필요.
- Score p(NG), lo≤hi: p<lo→OK, p≥hi→NG, 나머지 REVIEW; 비정상/손상 input→ERROR. lo=hi 일 때 경계 NG. NaN/범위외/추론 예외 ERROR 우선. Coverage=(OK+NG)/전체 시도, 조건부 지표 분모 0은 N/A. 자동 판정 유효성은 coverage 및 미검출·과검출·보류/오류 리스크를 함께 해석. 실제 불량 REVIEW/ERROR를 TP/TN으로 포함하지 않는다.
- 독립 test를 튜닝에 쓰면 더 이상 독립 평가가 아니다. 선택/threshold freeze/hash 후 test 1회 원칙; 추가 튜닝이 필요하면 별도 holdout 승인 후 새 실험. 비교 조건/분모/정책 같지 않으면 직접 순위 금지.
- 교육용 소형 가상 문제와 제조 평가를 구분하고, mAP와 분류 정확도를 동일 지표로 비교하지 않는다.

## 8. 검수 상태·인수 게이트

| Gate | 현재 | 해제 조건 |
|---|---|---|
| G0 R04 범위/방법 결정 | HOLD | §11 일괄 확정 |
| G1 A~E 교육자산 | NOT_RUN | 실제 진단·학습서·시뮬레이션·실습·Mutation 검수 |
| G2 합성 실험 유효성 | FAIL (R03) | 새 승인 기준 및 독립 검증 결과; 과거 FAIL 영구 보존 |
| G3 실제 제조 권리·그룹 | HOLD | R02 명시 요구, 승인 증거 |
| G4 제조 실행/성능 | NOT_RUN | G3 후 M0/M1, 가능 시 M2, independent test, 실제 파일 검사 및 비교 검증 |
| G5 공식 평가 | HOLD | 기관 회신·승인, 공식 평가 방식 확정 |
| G6 G/H 강의록/리허설 | NOT_RUN | 145장 전수 교육/시각 검수, 24/24 시간 리허설; 학습자 관측 없으면 별도 NOT_RUN |
| G7 Windows | NOT_RUN(제외) | 사용자 변경 승인 없으면 제외 그대로 |
| G8 최종 인수/병합·이관 | HOLD | 필수 gate 충족 및 최종 사용자 승인 |

각 단계 산출물 PASS는 해당 범위만. 조건부 PR은 미해결 gate와 차단 항목을 목록화한다. 검수 불가 시 별도 FAIL/NOT_RUN/HOLD 및 재개 조건, 승인된 범위만 생산한다.

## 9. Review Focus (예외 및 차단 테스트)

| 실패 위험 | 소유 단계·검수 |
|---|---|
| 데이터 누수/그룹 추정, test 기반 튜닝 | A/D/F `test_frozen_test_no_leak`, 그룹 근거 없으면 HOLD; 동일 파일 hash≠물리 독립성 |
| 모의·실측·합성·제조 혼동, coverage=0 및 분모 N/A | A/C/F/G `test_zero_coverage_na`, 16 REVIEW→0 coverage·N/A; 이전 GPU FAIL 보존 |
| GPU 미할당·fresh 환경·손상 파일·입력 채널 | D/E/F/H `test_error_never_ok`, 대체 CPU 경로 실행 확인·M01/12 |
| 오프라인 HTML 경계/초기화·교시 시간 부족 | C/H offline network=0, invalid input·reset·export 및 50분 실측/기본 과제 분리 |
| 학생 정답/권리 미확인 파일·제조 raw 유출, CI PASS 오해 | B/E/I `test_allowlist_no_private`, strict-release 차단, 공개 후보 hash·권리/정답 확인 |

## 10. 검수·게시 운영 및 완료 보고

- 단계마다 작업 지시문 본 절 참조, 실제 실행 명령/관측/결함과 수정·재검수·commit을 기록. 새 할 일은 승인 기준을 명확히 지정하고, 작업 단계별 사용자 의사결정은 일괄 요청. 전체 진행은 단계 의존성에 맞춰 재개, 권리·기관 대기는 독립 교육 자산 진행을 불필요하게 중단시키지 않는다.
- CI는 학생 저장소에만 둔다. R03 CI·소스 원본 보존. R04 경로 전용 검사 추가는 실행 단계에서 별도 작업, 검토 PR base R03, main 수정/merge/tag/Instructor 이관 금지. PR 제목/본문에 조건부 초안, 기반 SHA, 신규/변경 파일 수, CI, gate 상태를 표시.
- 이번 회차 자기 검토: A~I 계획, 경로/의존성, 공통 기준, 산출물·검증·실행권리/정답 보호, R03 출처 원장, 단계별 작업 지시·차단 기준을 포함. 실제 R04 진단·구현·실행 전이며 신규 성능/교육 효과를 주장하지 않는다.

## 11. R04 필수 의사결정 일괄 요청 (신규 권장 범위)

| ID | A (권장) | B | C |
|---|---|---|---|
| R04-Q01 품질 진단 | 145장 전수, 100점/85 목표·중대 오류 0 | 핵심 24교시 우선 후 확대 | 배점 별도 조정 |
| R04-Q02 강사용 학습서 | 24교시 비공개 상세 MD, 초·중·고급 | 핵심 주제 우선 | 별도 문서 형식 |
| R04-Q03 시뮬레이션 | SIM01~18 단일 offline HTML, 3단계/기록/실제 브라우저 검수 | 핵심 SIM 축소 | 교시별 HTML 분리 |
| R04-Q04 실습·Mutation | 24교시 경로+M01~12, 2단계 힌트·기본/심화 | 핵심 LAB/Mutation 우선 | 신규 범위 별도 |
| R04-Q05 실행·실패 진단 | F0 합성 CPU/GPU 진단 및 반복 실험, 제조는 기존 gate 후 | 기존 증거 기반 가설만 | 다른 모델/데이터는 별도 승인 |
| R04-Q06 강의록·리허설 | 145장 유지, 24교시 강사 실측 우선/학습자 가능 시, 변경 영향 검수 | 일부 대표 교시 우선 | 장수/리허설 변경 별도 |
| R04-Q07 검사 유효성 기준 | F0/F1 전 val-only 및 holdout 기준안 작성→수치 사용자 승인 후 평가 | 기관 기준 우선 | 별도 제조 현장 기준 |
| R04-Q08 개발·게시 | A~I 단계 순차·F0 독립, 학생 draft CI·비공개 보관·최종 별도 인수, native 실행 | 사용자 명시 승인 후 병렬 분담 | 범위/방법 별도 |

회신 예시:
```text
R04 의사결정 일괄 확정:
R04-Q01~08. A
추가 요구사항: 없음
R04-A~I 수행 가능 범위 진행. 기존 HOLD/FAIL/NOT_RUN 보존.
```

Q01~08 결정 후 각각 원장에 반영하고 실행 가능 부분을 진행한다. Q07에서 수치 자체를 아직 승인한 것으로 간주하지 않으며, 독립 test 평가 전 기준의 실제 합의가 필요하다. 권리/기관/실행환경 및 외부 비용 승인 등 기존 HOLD 해제 조건은 이 결정으로 대체하지 않는다.
