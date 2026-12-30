# P08-R03 대표 파일럿 제작 및 검수 (2026-12-30)

## 범위와 상태
Q01~08 A 확정. P01/P05/P17 각 6장 + 공통 표지 1장 = 19장. R01 49장은 보존. R03-C 사용자 디자인·교육 깊이 검토 대기(HOLD); 승인 후 템플릿 잠금 및 나머지 21교시 126장 제작, 일차별 3개/통합 PPTX 및 24교시 학생·강사 MD. 최종 통합 145장 목표. 일차별 표지는 별도 메타 구성으로 통합 표지 중복 금지.

| 항목 | 상태 | 증거 |
|---|---|---|
| 파일럿 저작 | PASS | P01-S01~06, P05-S01~06, P17-S01~06; 문제·개념·메커니즘·코드·실습·검증 순서 |
| 파일럿 PPTX 검수 | PASS | 19장 렌더 시각 검토, 19장 재열기, 16:9, geometry findings 0/warnings 0, package findings 0; 노트 19장 |
| 학생용 MD | PASS | 3개, 각 50분 계획, 기본/심화·예측/관측·상태 기록 |
| 강사용 MD | PASS | 3교시 비공개 초안 별도 보관, 학생 PR에는 포함하지 않음 |
| 시각 자료 | PASS | 자체 가상 도식 및 표, 승인되지 않은 사진/가중치/데이터 없음 |
| 신규 Colab 실행 | NOT_RUN | 기존 S0/S1 및 P07 CPU fixture 관측만 활용 |
| 실제 제조 M0/M1/M2 및 독립 제조 평가 | NOT_RUN | VisA 권리·그룹 HOLD 유지 |
| P05 기존 합성 검사 유효성 | FAIL | 자동 판정 0, coverage 0; 실행 PASS와 분리 |
| Windows 실행 | NOT_RUN | 검증 제외 |
| P06 공식 평가 | HOLD | 기관 회신 대기 |
| 교시별 실측 리허설 | NOT_RUN | 계획 시간만 제시 |
| 파일럿 승인 및 템플릿 잠금 | HOLD | 사용자 검토 후 진행 |
| 전체 제작 및 인수 | NOT_RUN/HOLD | 제작 대기 / 최종 인수 HOLD |

검수는 artifact-tool 렌더/재열기 및 OOXML 구조 검사이며 Windows PowerPoint 실제 열기와 동일하지 않다. 학생 후보 PR의 CI는 별도 GitHub Actions 실행 결과로 판단한다.

## 유지하는 원본 및 증거
Git blob SHA 기준 원본 일치:
- P08_DAY1_LECTURE_KO.md: 39cd491748cff8888ebef76e5315abb5fa793cbb
- P08_DAY3_LECTURE_KO.md: eaa03024534aadde05e9dffdbece42db58f38ec9
- P05_EXECUTION_EVIDENCE_KO.md: 6901188c090d8ff6f430ce9a08ded3eae6362c09
- p05_lab/train.py: 824ead97d417aadca3fdd7542f11a8ba1bfcfa6a
- p05_lab/core.py: f761dac9303b757dd145f4f31241affa8ef461ee
- p05_lab/student/synthetic_colab.ipynb: 1894539b8bacd0cb9dfafa3e225b4a67bc2091e1
- p07_lab/cpu_workshop.py: c9514c7c3f07e80b34833d515f524a5429357291
- p07_lab/cpu_workshop_colab.ipynb: a59a4b5d0f924e20bec70f66b140d3d02c6ffc41
- p07_qa/session_map.json: 83bc47ed5b663d0ea72f1bf446c46dc8b5aa6d1e
- p08_slides/P08_VISION_AI_24_PERIODS_KO_R01.pptx: 82a9a3ae977c28733811c7707b3d701ce6eb65f5

PPTX SHA256: 5d4cb7c45b634645e7d6d5481c13b8a782e3fcafeca9370c303884b3b590239e

## 재현
pilot_content.json은 슬라이드 원고, build_pilot.mjs는 artifact-tool 빌더 (Node 환경에 @oai/artifact-tool 필요). 코드 조각은 설명용이며 별도 실행 가이드의 Colab을 사용한다. 학생용 가이드에는 공식 시험 정답·제조 비검증 수치의 실측 주장 없음.

## 승인 요청
파일럿의 디자인, 내용 깊이, 시각화 방식, 실습 가이드를 확인 후 "P08-R03-C 파일럿 승인. 템플릿 잠금 및 R03-D~H 진행"으로 확정한다. 승인 전 145장 본제작, main 병합, 태그, Instructor 이관 금지.
