# P07 리허설 및 실행 검수 원장 R01
교시별 명령과 결과 확인. 문서상 시간 배분은 P04 기준이며 수업 시간 실제 리허설은 아직 NOT_RUN. P10/P24 평가 20분 제안은 기관 HOLD.
| 교시 | 실행/검토 경로 | 기대 결과 | 현재 확보 증거 |
|---|---|---|---|
| P01 | Day1 개념 사례 선정 | 출력 단위·선정 이유 | 문서 PASS / 수업 NOT_RUN |
| P02 | CPU workbook | manifest 6행·누수 거부 | 로컬 PASS |
| P03 | Colab 런타임/CPU 이미지 | 환경·RGB/shape | P05 T4 관측 재사용 / P07 Colab 재확인 별도 |
| P04 | train.py 설계 읽기 | 동결·head·설정 | 정적 검토 PASS / 실제 NOT_RUN |
| P05 | P05 synthetic_colab | S0/S1 로그 | P05 실측 재사용 PASS(실행)/FAIL(유효성), 제조 HOLD |
| P06 | P05 로그 분석 | loss/val 분리 | 기록 존재, 수업 NOT_RUN |
| P07 | 설정 diff | LR만 변경 | 설계 PASS / 실제 NOT_RUN |
| P08 | train.py/frozen 구조 | 모델 계보 | 정적 검토 / 실제 NOT_RUN |
| P09 | P05 S0/S1 | 결과 비교 | 기존 합성 실측, M1 NOT_RUN |
| P10 | 선택 계획/W01 | val 선택, 개인 평가 | 공식 평가 HOLD |
| P11 | 가상 기준표 | 모호 REVIEW | 문서 PASS / 수업 NOT_RUN |
| P12 | CPU workbook | 라벨·그룹 | 로컬 PASS(합성) |
| P13 | CPU workbook | RGB 32×24→224×224 | 로컬 PASS |
| P14 | 증강 정책 | train-only | 문서 PASS / 수업 NOT_RUN |
| P15 | CPU workbook | test 변경 거부 | 로컬 PASS |
| P16 | M2 설계 | 설정 유지/v1만 | 실제 M2 NOT_RUN |
| P17 | CPU workbook | 6건 가상 지표 | 로컬 PASS |
| P18 | CPU workbook | FP/FN/REVIEW/ERROR 분리 | 로컬 PASS |
| P19 | P05 로그 | 합성 coverage 0 / 실제 공란 | 기존 증거 재사용 |
| P20 | CPU workbook | bbox OK/NG/NG | 로컬 PASS(가상), 실제 YOLO NOT_RUN |
| P21 | CPU workbook | OK/REVIEW/NG/ERROR/ERROR | 로컬 PASS(가상) |
| P22 | CPU workbook/adapter 읽기 | 파일 오류 별도 | 로컬 PASS(가상), Windows 제외 |
| P23 | E23 보고서 틀 | 근거·한계·개선 | 문서 PASS / 수업 NOT_RUN |
| P24 | E24 발표/W02 | 팀/개인 평가 분리 | 공식 시험 HOLD |
시간 검증: [session_map.json](p07_qa/session_map.json) 24×50=1200분, 휴식 240분. 실제 현장 강의시간·교시별 소요시간 측정은 NOT_RUN. 
