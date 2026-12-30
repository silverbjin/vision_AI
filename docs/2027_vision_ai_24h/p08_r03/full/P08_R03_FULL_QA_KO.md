# P08-R03-D~H — 상세 강의록 제작·검수 기록
기준: 2026-12-31 KST / 승인 파일럿 commit 083ae1b10833837c0df7a0f65f4d4af9fe282cff. 기존 49장 R01·19장 파일럿 보존. 조건부 학생 공개 후보, 최종 인수 HOLD.

| 단계 | 판정 | 근거 |
|---|---|---|
| C 템플릿 잠금 | PASS | 사용자 A 승인, 별도 잠금 문서 |
| D 본문 제작 | PASS | 24교시 학생 MD, 비공개 강사 MD 24교시; E01~24·일차별 8교시·NCS 10/비NCS 14·1200분(평가제안 40분은 일반복습) |
| E PPTX/시각 | PASS | 통합 145장, 일차별 각 49장, 편집 가능한 시각 구성 144개(교시 24개 핵심 시각 포함), 원본/슬라이드/권리 원장 |
| F PPTX 검수 | PASS | 4개 PPTX 재열기 145/49/49/49, 292장 렌더, 일차 본문 144장 통합과 픽셀 동일, 통합 145장 전수 축소 컨택트 시트 검토 + 대표 장표 개별 검토; geometry 0 findings/0 warnings, package 0 findings, 노트 292장 검사 |
| F 정적 검수 | PASS | validate_r03.py 및 source_manifest.json; 로컬 정적 검사 범위에 한함 |
| G 기존 증거 계승/CPU 재실행 | PASS | 원본 Git blob 동일; 기존 P07 CPU fixture와 P05 합성 기록 계승. 로컬 Linux CPU 워크북/단위 테스트 5/5 PASS; qa/local_cpu_regression.json |
| G 기존 합성 검사 유효성 | FAIL | S0/S1 독립 합성 test 16건씩 모두 REVIEW, 자동 판정 coverage 0, 자동 판정 지표 N/A; 실행 자체 PASS와 분리 |
| G 신규 Colab CPU 대표 실습 | PASS | 원본 노트북 Run all, 코드 2/2, 출력이 로컬 CPU fixture와 완전히 일치(qa/colab_cpu_rehearsal.json) |
| G 신규 무료 Colab GPU 합성 대표 실습 | PASS | T4 S0 3.254초 / S1 0.519초, test 16건씩·파일 검사 16건·종료 마커 확인; qa/colab_gpu_rehearsal.json. 초기 연결 시도 기록(qa/colab_gpu_attempt.json) 이후 성공 |
| G 신규 합성 검사 유효성 | FAIL | S0/S1 test 16/16 REVIEW, coverage 0, precision/recall/F1 N/A. 실제 제조 성능 아님 |
| G 교시별 실제 시간 리허설 | NOT_RUN | 계획 시간만 검수, 교시 실제 수업시간 미측정 |
| G 제조 M0/M1/M2/독립 test/실제 파일 검사/BOLTS | NOT_RUN | 실제 raw/그룹/가중치 사용 및 권리 승인 HOLD |
| G Windows 웹캠 | NOT_RUN | 사용자 지시에 따라 실제 실행 제외; 640×480 10 FPS 목표는 실측 아님 |
| H 공식 평가/최종 인수 | HOLD | 기관 W01/W02·합격 기준 회신, 권리/실제 제조 검증 미충족; 병합·태그·Instructor 이관 금지 |
| H 학생 공개 후보/CI | PASS | 최초 제작 commit 49ea4c7e0e5be222aeea8a017a403eca1164340b 원격 52/52 blob 일치 및 push/PR CI 4/4 success. 후속 실행 증거 변경 commit CI 별도 확인 |

## 검수 범위 및 재현
- 원본 P04/P07/P08 및 P05/P07 실습 코드 변경 없음. R03 장표 코드 블록은 설명용 조각, 기존 노트북/워크북의 실제 명령 따름.
- 시각은 원본 도식·표·가상 수치만 사용. 외부 이미지·제조 모델·데이터 및 비공개 시험 정답·강사 스크립트 미포함.
- 전체 렌더는 artifact-tool 결과, Windows PowerPoint 앱에서의 실행/투사 확인은 아님. 전체 원본 크기 육안 검토 및 현장 투사 검수까지 완료되었다고 주장하지 않음. 대표 개별 검토와 전체 축소 시트 검토 병행.
- 각 교시의 예정 시간/경로 및 검증 상태: qa/rehearsal_matrix.json. CPU 결과 사례는 모의 점수/fixture이며 실제 제조 성능이 아님. 실측 교육 시간, GPU 배정/학습, 실제 제조 검사 및 평가 미충족 상태를 구분.
- 원격 GitHub CI는 별도. 구조 검사 PASS는 데이터 권리 및 실제 모델 검증 승인 아님.
