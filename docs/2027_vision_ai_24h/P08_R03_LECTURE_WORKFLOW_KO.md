# P08-R03 — 24교시 상세 강의록·시각자료 제작 워크플로우 (승인 요청안)

- 기준일: 2026-12-30 KST
- 기준 브랜치: docs/p08-finalization-r01 / PR #8 draft / 기준 commit `e9beee8fb8d3861b530e5bc8e9edd2afb7b59640`
- 범위: **제작 계획·설계·의사결정 수립**. 새 PPTX/시각자료/강의록 본문은 결정 후 제작. 기존 R01 유지. 최종 인수 HOLD.
- 본 문서는 학생 공개 저장소에 올릴 수 있는 제작 계획이며 비공개 시험·정답·원본 이미지·가중치·승인 전 실제 로그를 포함하지 않는다.

## 1. 기존 자산 대조 및 설계 불변 조건

R01 PPTX blob을 base64로 수신, ZIP 매직 확인. R01 검수 보고서의 49장(표지 1 + 교시당 개념·실습 각 1장) 및 P08 visual_map 24개 교시, P07 session_map, P04 계획의 E01–E24·시간·NCS 형태를 대조했다. R01 시각 검수 증거는 이전 보고서를 계승한 것이며 이번 회차에 실제 PPTX 렌더 재검수를 하지 않았다. R01 상세 확장 시 개념→메커니즘→코드/실습→오류→증거를 보강하고 기존 교시별 목적 및 기본/선택 심화를 보존한다.

- 일정 2027-09-07~09, 8교시/일, 50분×24=1200분 순교육 + 10분×24=240분 휴식. 기관 명목 24H의 인정 방식은 별도.
- NCS 10교시/비NCS 14교시, 원문 요소 배정 1/2/2/5, 블록 A4 B4 C2 D6 E4 F4 불변.
- 팀 2~3인; 혼합 역량. 기본 공통, 심화 선택·미수행 감점 없음. AI 생성·디버깅 적극 활용하되 검증 기록; 공식 개인 평가 AI 사용 금지.
- 주력 VisA candle/MobileNetV3-Small, 비교 BOLTS/YOLO11s. P08-R02 원본·hash 대조 PASS는 권리/물리 그룹 승인과 별개. P05 실제 학습/독립 test/실제 파일 검사/BOLTS NOT_RUN, 권리 HOLD. 기존 합성 실행 PASS, coverage 0 FAIL 보존. P06 회신/평가 HOLD. Windows 실제 실행 제외 NOT_RUN. W01/W02 20분은 기관 승인 전 제안, 현재 복습/피드백으로 운영안 표기.
- M0→M1은 LR만 변경; M2는 M1 설정 유지, v1 train/val만 변경(가능 시). val에서 선택/threshold 동결, test 격리. 실제 제조 성능과 가상·합성 수치 분리. 웹캠 FPS 목표는 실측 아님.
- 기관 제출용 R03 DOCX 및 P04/P07 제출안의 간결함 유지; 상세 내부 교수안에만 운영 예외와 코드/예시를 둔다. 시험 문항/답안 및 비공개 노트는 학생 GitHub에 게시하지 않는다.

## 2. 제안 산출물 구조 (Q01~Q08 승인 전 가안)

| 산출물 | 단위 / 내용 | 저장 정책 |
|---|---|---|
| 교시 설계 MD | P01~P24 개별 원천, Day1–3 색인; 50분 타임라인/학습목표/핵심 메커니즘/예제/기본/심화/피드백/E ID | 공개 허용 후보만 학생 draft |
| 학생 PPTX | 공통 1표지+교시당 6장 기준=145장(계획값); 3개 일차 파일 및 전체 통합본. Day별 파일의 표지는 중복, 통합본에서 1개. | 학생 후보, R01 별도 보존 |
| 강사용 교수 해설 | 24개 교시: 등장 배경·정의·내부 동작·인과·코드 행별 해설·발문/오개념/답변·한계·대체 운영 | 비공개 초안, 최종 인수 후 승인 이관만 |
| 시각자료 | 교시별 1개 핵심 시각(최소 24개), 필요 시 보조; 편집 가능한 도식/표/차트 및 원천·캡션·텍스트 설명 | 직접 작성/권리 확인 후 후보 |
| 실습 연결 | 기존 P05/P07 notebook/워크북, 명령·예상/관측 결과·오류 재현·E01~24 템플릿; 신규 중복 실습 최소 | 기존 검증 자산 재사용 |
| 매핑/출처/QA | session/slide/visual/evidence manifest, asset-rights ledger, render QA, 실행 상태 및 변경 이력 | 시험·비공개 정보 제거 후 학생 CI |

슬라이드 6장 기본 패턴(교시별 시간에 맞게 밀도 조정, 장수는 목표이지 교육시간 아님): ①문제/예측 ②정의/비교 ③내부 동작·인과/핵심 시각 ④시연·코드·관측 ⑤기본 실습/선택 심화 ⑥결과 해석·제출·오류/확인질문. P10/P24의 평가 제안 20분은 일반 복습 장표로 조건부 편성하고 공식 문항 포함 금지. 심화/참고 장표는 부록 또는 강사용 MD로 분리하여 공통 진도에 영향 없도록 한다. 한 장의 핵심 메시지 1개; 슬라이드 글자보다 편집 가능한 도식, 표, 비교 중심. 수식/코드/축/단위는 읽을 수 있는 크기; R01 16:9 계열을 살리되 실제 투사 크기에서 검수.

## 3. 실행 워크플로우

| 단계 | 입력 → 수행 | 산출물 / 통과 조건 |
|---|---|---|
| R03-A 기준 동결 (이번 회차) | P04/P07/P08 SHA, R01 번호, NCS·교시·실행권리 게이트 정리 | 본 계획, Q01~Q08 PENDING; 기존 R01 불변 |
| R03-B 의사결정·콘텐츠 계약 | Q01~08 확정, 학생/강사 경계·장수·템플릿·시각 스타일 합의 | 결정 원장, 교시/장표/시각 ID 계약 |
| R03-C 대표 파일럿 | P01(개념), P05(학습 HOLD 분기), P17(수치 평가)로 MD+PPTX+시각 3교시 제작 | 대표 장표/시각·시간 점검, 오류/권리 표기 검토; 승인 후 템플릿 잠금 |
| R03-D 본문 확장 | P01~P24를 일차별 8개씩, 승인 템플릿대로 MD 먼저 작성 | 24/24 목표·시간·기본/심화·E ID, 기술/출처 대조 |
| R03-E 시각 및 슬라이드 | MD 기준 원천 제작, 49장 R01을 쌍으로 매핑/부분 재사용, 새 PPTX 생성 | 시각 ID·캡션·권리·출처·slide ID 일치; 학생/강사 분리 |
| R03-F 정적/시각 QA | source SHA 고정, Markdown/링크/매핑/장수/시간/비공개 유출 검사, PPTX 전체 렌더·원본 크기 검수 | 24/24 매핑, 장표 100% 렌더·검토, 잘림/겹침/경계 이슈 수정 재렌더, 파일 열림 확인 |
| R03-G 실행·리허설 연결 | 기존 P05/P07 증거를 SHA 일치 시 재사용, 바뀐 코드만 회귀, 승인 후 무료 Colab 대표 실습 전체 및 교시 실측 | 명령/환경/입출력/시간/장애/실행 PASS·FAIL·NOT_RUN·HOLD; Windows 제외 |
| R03-H 조건부 게시/최종 게이트 | 학생 후보만 PR #8 draft, CI 학생 repo만; 권리/기관/실행 게이트 검토 | 공개 허용 목록, 생성/원천/바이너리 SHA; 모든 필수 인수 충족 전 main/태그/Instructor 이관 금지 |

기술 변경이 없는 장표 설명 추가는 기존 실행 증거와 별개로 검수하며 무조건적인 학습 재실행을 피한다. 로컬/CI static PASS와 강의 실제 시간, Colab 실행 성능을 혼동하지 않는다. 최종 승인까지 권리 및 평가 미확정 내용은 별도 placeholder로 관리하며 실제 값이 나오면 해당 슬라이드·MD·근거만 교체 후 영향 범위 재검수.

## 4. 교시별 시각·실습 제작 백로그 (제안)

시간: 예측/개념/시연/실습/피드백, P10/P24 추가 20분은 공식 평가 제안 HOLD. R01 번호는 단일 통합본 기준. NCS 열은 P07 session_map의 원래 표기(비NCS는 해당 없음).

| 교시 | Day | NCS | R01 장표 | 분 | 핵심 시각 주제 | 제작 장면/비교 | 실습·상태 | 제출 |
|---|---|---|---|---|---|---|---|---|
| P01 | 1 | N1 | 2–3 | 5/15/10/15/5  | 검사 단위 4유형의 동일 물체 예시 | 가상 트레이의 정상·누락·표면 흠집 비교; 이미지 레이블/bbox/마스크/이상 점수 | MANUAL: 목적→출력→판정표 | E01 |
| P02 | 1 | N2 | 4–5 | 5/10/10/20/5  | 제품/촬영 그룹과 split | 가상 다각도 그룹을 train/val/test로 배치; 동일 그룹 교차 시 경고 | CPU manifest, 그룹 오류 거부; VisA 그룹 HOLD | E02 |
| P03 | 1 | N2 | 6–7 | 5/10/10/20/5  | RGB·텐서·환경 | RGB 채널/resize/normalize 단계와 GPU 확인; 잘못된 shape 비교 | COLAB 환경 출력, CPU 이미지; weight 권리 HOLD | E03 |
| P04 | 1 | N3 | 8–9 | 5/15/10/15/5  | 전이학습과 학습 변수 | MobileNetV3-Small 개념 feature/head, 동결/학습 파라미터 색 분리 | MANUAL 설정 비교; 모델 코드·가중치 별도 | E04 |
| P05 | 1 | N4 | 10–11 | 5/10/5/25/5  | 학습 루프·loss | batch→forward→loss→backward→optimizer; 시간 구간 도식 | GPU S0/S1 합성 기록 활용 또는 실행; M0 HOLD/NOT_RUN | E05 |
| P06 | 1 | N4 | 12–13 | 5/10/10/20/5  | 학습 곡선·과적합 | 가상 정상/과적합 곡선, train/val 분리; 관측→가설→검증 | MANUAL 곡선 해석; 실제 결과는 승인 후 | E06 |
| P07 | 1 | N3 | 14–15 | 5/15/10/15/5  | LR 단일변수 실험 | LR 변화만 강조한 설정 diff, 다른 변수 고정 | MANUAL M0/M1 비교 설정 | E07 |
| P08 | 1 | N4 | 16–17 | 5/10/10/20/5  | 체크포인트·재현 | 초기화→설정→checkpoint→해시 계보, 실패 재시작 경로 | MANUAL M1 준비·계보 | E08 |
| P09 | 2 | N4 | 18–19 | 5/10/5/25/5  | 동일 조건 비교 | M0/M1 LR만 변화한 나란한 카드, 시간·val 표 | GPU 합성 S0/S1 비교; 제조 M1 NOT_RUN | E09 |
| P10 | 2 | N4 | 20–21 | 5/5/5/10/5 + 20(제안/HOLD) | 선택/저장·test 봉인 | val 기준 선택→threshold/hash 동결→test 잠금 해제 | ASSESS 일반 개념 복습; W01 HOLD | E10 |
| P11 | 2 | - | 22–23 | 5/15/10/15/5  | OK/NG/REVIEW 기준 | 직접 제작한 표면 결함 모식도·조명/자세 변화 비교 | MANUAL 라벨 기준과 예외 | E11 |
| P12 | 2 | - | 24–25 | 5/10/10/20/5  | 라벨·원본 이력 | 원본/변경 라벨 쌍과 감사 로그 | CPU train/val 합성 manifest | E12 |
| P13 | 2 | - | 26–27 | 5/10/10/20/5  | 전처리 규격 | 동일 가상 이미지의 resize/letterbox 비교, RGB·ROI | CPU 이미지 처리; 왜곡 확인 | E13 |
| P14 | 2 | - | 28–29 | 5/15/10/15/5  | 증강·불균형 | 원본과 밝기/회전 증강; 결함 보존/소실 대조, 클래스 막대 | MANUAL train-only, 의미 보존 | E14 |
| P15 | 2 | - | 30–31 | 5/10/10/20/5  | v0/v1 데이터 계보 | manifest diff와 test hash 잠금, 그룹 겹침 경고 | CPU changed_test REJECTED | E15 |
| P16 | 2 | - | 32–33 | 5/10/10/20/5  | M2 데이터 효과 | M1 설정 동일, v1만 변경한 쌍 비교 | MANUAL 계획; 가능 시 승인 제조 M2 | E16 |
| P17 | 3 | - | 34–35 | 5/15/10/15/5  | 혼동행렬·coverage | 2×2 행렬과 REVIEW/ERROR 별도 레인; 가상 수치 수동 계산 | CPU 지표·분모 0=N/A; NG positive | E17 |
| P18 | 3 | - | 36–37 | 5/10/10/20/5  | 오검/미검 | 정상→NG와 불량→OK를 자체 예시 이미지로 대조 | CPU 가상 판정·원인 가설표 | E18 |
| P19 | 3 | - | 38–39 | 5/10/10/20/5  | 모델 비교 | 동일 test/정책 비교표; M0/M1/M2 공란 및 NOT_RUN | MANUAL 실제 S0/S1 coverage 0 FAIL 구분 | E19 |
| P20 | 3 | - | 40–41 | 5/10/15/15/5  | 객체탐지 미니 | 가상 bbox·class·score→중복/누락→수량 판정; NMS 개념 | CPU bbox_rule; BOLTS/YOLO HOLD | E20 |
| P21 | 3 | - | 42–43 | 5/10/10/20/5  | 공통 검사 엔진 | 파일→RGB→점수→판정→로그, 파일 오류 분기 | CPU 가상 파일 검사; 실제 모델 별도 | E21 |
| P22 | 3 | - | 44–45 | 5/10/10/20/5  | 파일/웹캠·UI | 파일/프레임 경로·예시 검사 화면·지연 구간 분리 | CPU 파일 화면; Windows/FPS NOT_RUN | E22 |
| P23 | 3 | - | 46–47 | 5/10/10/20/5  | 보고·개선 | 관측→가설→변경→새 holdout 검증, 증거 연결 | MANUAL E23 보고서·AI 검증 | E23 |
| P24 | 3 | - | 48–49 | 5/5/5/10/5 + 20(제안/HOLD) | 팀 발표·개인 확인 | 팀 산출물/개별 기여/피드백 흐름; 형성평가와 공식 분리 | ASSESS 일반 복습; W02 HOLD | E24 |

## 5. 교시 템플릿과 검수 계약

각 교시 MD 필수 필드: period/day/NCS/원본 블록/goal/time_breakdown/E ID/R01 slide IDs → 배경과 현장 질문 → 정의/전제 → 입력·처리·출력/인과(식·코드 필요한 경우) → 시연 명령·예상/실제 결과와 조건 → 기본 활동(단계/완료 기준) → 선택 심화 → 오류·한계·fallback → 발문/개별 설명 → 제출 및 자체 확인 → 출처/권리/실행 상태. 공개 MD에서는 형성평가 질문만, 비공개 정답·강사 수업 스크립트 별도.

시각 원장 필수: visual_id, period, slide_id, source_path/hash, 제작 방법, 권리/출처 및 변경 이력, 단위/수치 유형(가상/합성/실제 관측), caption, alt text, public_candidate, approval_state. 시각은 실제 데이터처럼 오인되지 않도록 표시. 공식 데이터 이미지, 정확한 원본/가중치, 실제 로그는 개별 공개 승인 없이는 사용/게시 금지. 실제 사진이 필요하면 권리 확인된 실물 또는 직접 촬영(기관 승인), 그 전에는 자체 가상 도식. 생성 시각은 설명용 가상이라고 명시. 모델 계층은 공식 코드 범위를 넘는 추정을 피한다.

slide manifest 필수: stable slide ID(예: P17-S03), R01 reference, period, core/optional, slide title, visual IDs, source MD, evidence IDs, claim provenance, expected runtime status. 원천 MD→장표의 일관성 검수; 표/수식/코드 읽기 가능, 문구와 시각 구조 대응, 발표 화면 가독성, 한글 글꼴 대체 점검, 실제 제조 수치·기관 시험 미확정 문구 잔존 검수. PPTX 렌더링을 Windows 실행 검증으로 간주하지 않음.

QA 게이트: 24교시/E 24개 고유, 1200분, Day 8/8/8, NCS 10/비NCS14 및 요소 1/2/2/5; 기본/심화·명령·해석/제출 유효; 시각 출처/권리 누락 0; slide ID 중복/파일 링크 끊김 0; 실제 렌더 전체 검수와 결함 수정; 실행 증거 구분 및 금지 자산/비공개 시험 유출 0. 검수 실패는 수정 후 재검수; 외부 승인 대기는 HOLD, 미실행 NOT_RUN. 강사만 아는 시연 결과는 실행 전 예상으로 기재.

## 6. 기준 자산 blob SHA (GitHub 조회)

| 파일 | Blob SHA |
|---|---|
| [P04_SESSION_PLAN_KO.md](P04_SESSION_PLAN_KO.md) | `b616181151b440f9eb8bc25847eb22eb99c245c0` |
| [P04_NCS_TRACEABILITY_KO.md](P04_NCS_TRACEABILITY_KO.md) | `f12a5c8bc10c5a40cdc877ea7d0d994c52909791` |
| [P07_DAY1_LECTURE_KO.md](P07_DAY1_LECTURE_KO.md) | `a0766f675623eb0f7a5a71af3d490ab6a4262fc1` |
| [P07_DAY2_LECTURE_KO.md](P07_DAY2_LECTURE_KO.md) | `a5e471a183999287770efad6cecb8364395e8466` |
| [P07_DAY3_LECTURE_KO.md](P07_DAY3_LECTURE_KO.md) | `4bf4b0f586da58ef800363ff1c216b192545b968` |
| [P07_STUDENT_LAB_GUIDE_KO.md](P07_STUDENT_LAB_GUIDE_KO.md) | `9247ef54d4042832d15f872856db702ba0f80dd9` |
| [P07_ACCEPTANCE_REPORT_KO.md](P07_ACCEPTANCE_REPORT_KO.md) | `f8926aaff4432425f52b0341ff1b088a5aa76c8d` |
| [P08_DAY1_LECTURE_KO.md](P08_DAY1_LECTURE_KO.md) | `39cd491748cff8888ebef76e5315abb5fa793cbb` |
| [P08_DAY2_LECTURE_KO.md](P08_DAY2_LECTURE_KO.md) | `d5c974480c32ccd7e5c665ed535230fb76b030f3` |
| [P08_DAY3_LECTURE_KO.md](P08_DAY3_LECTURE_KO.md) | `eaa03024534aadde05e9dffdbece42db58f38ec9` |
| [P08_TASK_PROMPT_KO.md](P08_TASK_PROMPT_KO.md) | `c2fa33feed5064e4ad5723ec9ab23ce46bed940c` |
| [P08_ACCEPTANCE_REPORT_KO.md](P08_ACCEPTANCE_REPORT_KO.md) | `dcaa09e2d5cd5ce6ab3bd216e357b62b5951cd0a` |
| [P08_REHEARSAL_MATRIX_KO.md](P08_REHEARSAL_MATRIX_KO.md) | `d79218ffdeaf779f551bf93eb93d3d2535af1fce` |
| [P08_RELEASE_POLICY_KO.md](P08_RELEASE_POLICY_KO.md) | `d1801886cdb48fceceaae1c2aca29aa40a2086c8` |
| [P08_RIGHTS_AND_EXECUTION_GATE_KO.md](P08_RIGHTS_AND_EXECUTION_GATE_KO.md) | `0171657853292ac46dfd2c11320926964a8520e0` |
| [p08_slides/visual_map.json](p08_slides/visual_map.json) | `7c5c66f0b5b6dfea6c5390c1af0f5a2e9579f98a` |
| [p08_slides/design.json](p08_slides/design.json) | `c9947972cd7048a7e83f46378238166cec4eb977` |
| [p08_slides/build_reference.mjs](p08_slides/build_reference.mjs) | `b1d94066f7b8207158f75abc30bd0707d5030c87` |
| [p07_qa/session_map.json](p07_qa/session_map.json) | `83bc47ed5b663d0ea72f1bf446c46dc8b5aa6d1e` |
| [PPTX R01](p08_slides/P08_VISION_AI_24_PERIODS_KO_R01.pptx) | `82a9a3ae977c28733811c7707b3d701ce6eb65f5` |

## 7. 현 상태

계획 수립 완료(PASS, 설계 문서 검수에 한함), R03 상세 PPTX/MD/시각 실제 제작 NOT_RUN, Q01~Q08 승인 HOLD. 기존 R01/P04/P07/P08과 P05·P06 HOLD 유지. [결정 요청](P08_R03_DECISIONS_KO.md). PR #8 draft 유지.
