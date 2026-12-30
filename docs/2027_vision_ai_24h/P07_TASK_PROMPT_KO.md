# P07 — 교육 자산 통합 및 최종 강의 운영 준비 (조건부)
입력: P04 교시 계획, P05 실습 및 실행 증거, P06 평가 청사진·기관 회신. P05 실제 제조 학습 HOLD, P06 기관 기준 HOLD 유지. P07은 확정된 부분만 통합; 보류 사유를 삭제하거나 가상 수치를 실측으로 전환하지 않음.
필수 결정 일괄 제안:
| ID | 의사결정 | 권장 |
|---|---|---|
| Q01 | 교재·강의록 범위 | 기본 공통 + 선택 심화, 내부 24교시 추적·제출용 간결안 구분 |
| Q02 | 실습 교재 형식 | 한국어 MD/Colab, 학생·강사 분리, 최소 의존성 |
| Q03 | 운영 장애 대응 | 무료 GPU 미배정/데이터 HOLD 시 적법한 합성·사전 승인 자료 및 분석, 상태 구분 |
| Q04 | 강의 리허설 | 교시별 시간/명령/결과 확인, Colab 실측 우선, Windows 제외 유지 |
| Q05 | 배포 및 버전 전략 | 공개 허용 목록만 GitHub, 비공개 답안·원본은 별도, 기관 제출 문서와 내부 증거 구분 |
| Q06 | 최종 인수 조건 | P05·P06 HOLD 해제 또는 사용자/기관 승인 범위 변경, 미완료 항목 명시 |
산출물 초안: 최종 운영 매뉴얼, 교시별 교안 및 실습 매핑, 검수 워크플로우, 장애 대체 시나리오, 배포 원장, 수업 전 리허설 및 인수 보고서. 결정 전 제작 범위를 임의 확장하지 않는다.

## R01 확정 및 수행
Q01~06 및 Q05 B(학생/강사 별도 repo) 확정. [결정 원장](P07_DECISION_REGISTER_KO.md), [분리·이관 정책](P07_DISTRIBUTION_POLICY_KO.md), [Day1](P07_DAY1_LECTURE_KO.md), [Day2](P07_DAY2_LECTURE_KO.md), [Day3](P07_DAY3_LECTURE_KO.md), [학생 가이드](P07_STUDENT_LAB_GUIDE_KO.md), [기관 간결안](P07_INSTITUTION_SUMMARY_KO.md), [운영](P07_OPERATIONS_AND_FALLBACK_KO.md), [리허설](P07_REHEARSAL_MATRIX_KO.md), [CI](P07_CI_GUIDE_KO.md), [검수](P07_ACCEPTANCE_REPORT_KO.md), [P08](P08_TASK_PROMPT_KO.md). 학생 CI만 수행. Instructor 초기화 완료, 핵심 자산 이관은 승인 후. P05/P06 HOLD 유지.
