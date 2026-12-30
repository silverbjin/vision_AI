# P08 R01 조건부 인수 검수
기준 P07 0c9a68835f449aa67165bf0e8d769b6386036443. 실행/게시 소스 a330c1abbe3d62e2c978a5312495fb68c967854a. 2026-12-30 KST.
| 항목 | 판정 및 근거 |
|---|---|
| Q01~06 반영 | PASS (결정 원장) |
| Markdown 24교시, 3일, 기본/심화 | PASS(조건부 초안), 24 ID, 1200분, NCS 10+14 |
| PPTX R01 | PASS(파일 구조/교시 매핑), 49장(표지 1+개념 24+실습 24), 49장 렌더 생성, 전체 montage 검토 및 대표 5장 원본 크기 확인. geometry 검사 0 findings/0 warnings, speaker notes 49장. 실제 Windows PowerPoint 실행 NOT_RUN. |
| 실제 Colab | P07 CPU 합성 fixture PASS 재사용, P05 GPU S0/S1 실행 PASS/자동 판정 coverage 0 FAIL 재사용. P08 신규 Colab 런타임 재실행 NOT_RUN. |
| 데이터·weight | VisA CC BY 4.0 공개 표시 재확인 PASS, 제품/촬영 그룹·정확한 원본/weight 권리 및 BOLTS 원출처 HOLD |
| M0/M1/M2·실제 BOLTS·독립 test | NOT_RUN |
| 기관 공식 평가 | HOLD(회신 확인 불가), 모의 시행 NOT_RUN |
| 교시별 실제 시간 리허설 | 0/24 NOT_RUN, 계획 기록 24/24 |
| GitHub 최초 게시 읽기 검수 | 14/14 PASS (binary blob 포함), P04~P07 및 실행 코드/노트북 10/10 blob 불변 |
| 원격 학생 CI | [push](https://github.com/silverbjin/vision_AI/actions/runs/52737644517), [PR](https://github.com/silverbjin/vision_AI/actions/runs/52737697224) 모두 completed/success. P07 계약, P08 계약, P05 단위 회귀/CPU 워크북. 실제 학습·권리·교시시간 미판정. |
| 공개 후보 원장 | 경로 20개/20개 blob 확인. 최종 허용 목록 공란(HOLD). |
| Windows 실제 검증 | NOT_RUN(승인 제외) |
| main 병합·release tag·Instructor 핵심 이관 | NOT_RUN |
| P08 최종 인수 | **HOLD** |
## 다음 작업
기관 I01~I10 회신, 정확한 MobileNetV3-Small weight 조건 및 VisA 원본/촬영 그룹 증거, BOLTS 정확한 버전/원출처·YOLO 조건 확보. 승인된 실제 학습/독립 평가/파일 검사 및 대표 실습 전체 Colab 검증 후 실제 시간 리허설 진행. 강의록 장표는 교시당 개념·실습 2장 구성의 R01 초안으로 실제 결과와 추가 설명/시각자료를 보완할 수 있음. 기관 승인 후 P10/P24 및 평가 자료 확정. 최종 인수 전 배포하지 않는다. [PR #8](https://github.com/silverbjin/vision_AI/pull/8) draft 유지.


## P08-R02 추가 증거
공식 VisA 원본 전체 다운로드·SHA256, 공식 candle split 1,100/1,100 대조, 원본 주석 1,100/1,100 join, MobileNetV3-Small 정확한 weight SHA 대조: PASS(실제 무료 Colab CPU). 원본/가중치 공개 미게시. 물리 그룹·weight 사용권·기관 반입 승인 HOLD; M0/M1/M2 및 독립 test NOT_RUN. 상세 [P08_R02_PROVENANCE_REPORT_KO.md](P08_R02_PROVENANCE_REPORT_KO.md). 기존 P05/P06 및 최종 인수 HOLD 유지.
