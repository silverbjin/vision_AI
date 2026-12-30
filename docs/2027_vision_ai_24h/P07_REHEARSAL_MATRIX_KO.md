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


## R01 Colab 및 GitHub Actions 실행 증거 추가 (2026-12-30 KST)
- 소스 SHA: `8ed6b50b21576c315055fc07aea7b7d4201087c1` (Colab에서 git rev-parse HEAD 직접 확인).
- [실행한 Colab notebook](https://colab.research.google.com/github/silverbjin/vision_AI/blob/8ed6b50b21576c315055fc07aea7b7d4201087c1/docs/2027_vision_ai_24h/p07_lab/cpu_workshop_colab.ipynb), 무료 Python 3 Google Compute Engine CPU, Python 3.13.18, Pillow 13.0.0. 원래 2개 코드 셀 및 별도 SHA/버전 확인 셀 실행 완료.
- Colab 직접 출력 전사 (가상 점수/합성 fixture 한정, 모델 학습이나 실물 검사 성능 아님):
```json
{"scope":"SYNTHETIC_FIXTURES_AND_MOCK_SCORES_ONLY","manifest_rows":6,"group_leak":"REJECTED","fixed_test":"PASS","changed_test":"REJECTED","image":["RGB",[32,24],[224,224]],"boundaries":["OK","REVIEW","NG","ERROR"],"metrics":{"TP":1,"TN":1,"FP":1,"FN":1,"review":1,"error":1,"coverage":0.6666666666666666,"precision":0.5,"recall":0.5,"f1":0.5,"miss_rate":0.5,"false_alarm_rate":0.5},"bbox":["OK","NG","NG"],"file":["OK","REVIEW","NG","ERROR","ERROR"]}
```
- P02/12/13/15/17/18/20/21/22의 CPU workbook 공통 경로 Colab PASS(위 가상 테스트); 교시마다 실제 수업을 진행하거나 실제 제조 데이터를 검증한 것은 아님. P03 CPU 환경 확인 PASS; 기존 P05 T4 증거는 재사용, 새 GPU 실험 NOT_RUN.
- GitHub Actions push [run 52707292504](https://github.com/silverbjin/vision_AI/actions/runs/52707292504), PR [run 52707320683](https://github.com/silverbjin/vision_AI/actions/runs/52707320683): 둘 다 completed/success. 각 job course-qa의 정적 계약/단위회귀/CPU workshop 단계 success. 원격 CI는 학생 repo만 수행. 실제 수업시간 리허설, 제조 데이터, Windows, 공식 시험은 CI 대상 아님.
