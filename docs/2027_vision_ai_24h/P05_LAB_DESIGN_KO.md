# P05 실습 설계 R01
P04 24교시, NCS 10/비NCS 14 및 개인 서술형 유지. 각 행은 준비→실행→관찰/판단→제출 순서. 심화는 기본 완료 후 선택.
| 교시 | 준비 | 실행 | 관찰·판단 | 제출 |
|---|---|---|---|---|
| 01 | 검사 요구 | 4유형 출력 비교 | 제품 단위와 모델 출력 구별 | E01 선정표 |
| 02 | 승인 데이터 | 그룹별 분할 | 누수·권리 확인 | E02 manifest |
| 03 | Colab | CUDA·RGB·224 입력 점검 | shape/dtype/hash | E03 환경 로그 |
| 04 | 사전학습 모델 | head 교체·동결·LR 설정 | 학습 파라미터 확인 | E04 M0 설정 |
| 05 | v0 | M0 학습 | 시간·loss·checkpoint | E05 로그 |
| 06 | M0 로그 | 곡선 시각화 | 과적합 판단 | E06 해석 |
| 07 | M0 설정 | LR만 변경 | 나머지 동일 | E07 diff |
| 08 | M0 checkpoint | 로드·재현 | test 미사용 | E08 계획 |
| 09 | v0·동일 seed | M1 독립 초기화 후 학습 | 시간·val 비교 | E09 로그 |
| 10 | val 결과 | 모델 선택·저장 | hash·계보 | E10 및 W01 개인시험 |
| 11 | 승인 샘플 | 정상/불량 기준 작성 | 모호하면 REVIEW | E11 기준서 |
| 12 | train/val | 라벨 검수 | 원본 보존 | E12 변경표 |
| 13 | 이미지 | RGB·ROI·크기 표준화 | 왜곡·오류 확인 | E13 코드 |
| 14 | train | 증강·분포 비교 | val/test 무증강 | E14 정책 |
| 15 | v0 | v1 manifest 작성 | test 고정·그룹 누수 | E15 diff |
| 16 | v1·M1 설정 | M2 가능 시 학습 | 데이터만 변경 | E16 로그/미실행 |
| 17 | val/test | val 기준 고정 후 test 평가 | NG positive·분모 0 N/A | E17 지표 |
| 18 | 평가 결과 | 오검·미검 시각화 | 원인 분류 | E18 사례 |
| 19 | M0/M1/M2 | 동일 test 비교 | 미실행 명시 | E19 비교표 |
| 20 | 승인 BOLTS 모델 또는 자체 bbox | 클래스별 개수 판정 | 중복·누락 비교 | E20 출력표 |
| 21 | 선택 모델·파일 | 공통 검사 엔진 | 오류를 OK로 처리 금지 | E21 결과 |
| 22 | 기록 프레임 | Colab 검사·Windows USB 설계 | 실제 카메라와 구분 | E22 화면 |
| 23 | val·결과 | 개선 및 회귀 계획 | 기존 test 튜닝 금지 | E23 보고서 |
| 24 | 팀 결과 | 발표·피드백 | 개인 이해 확인 | E24 및 W02 개인시험 |
## 실행 계약
v0 manifest: relative_path,label,group_id,split,sha256. group_id는 제품/촬영 세션 근거로 부여, 불명확하면 HOLD. 파일 해시 및 그룹 교차 분할 금지. v1은 train/val만 변경하고 test 행/해시 동일. 공식 데이터 split을 그대로 쓸 경우에도 누수 확인. 권리 승인 전 다운로드/학습 금지.
M0/M1은 같은 사전학습 초기값, seed, batch, epoch, optimizer, 전처리, split을 사용하며 LR만 변경. 설계 기본값 224px, batch 32, epoch 5, AdamW, LR 0.001→0.0003 (실측 전 제안). M2는 M1 설정으로 v1 학습. 모델별 val 최적 checkpoint, test 개봉 전 선택/threshold 고정. 시간은 CUDA synchronize 포함 wall clock, 준비 시간 별도. M0 20분/M1 15분 목표.
검사 엔진: RGB→공식 normalize→softmax NG 확률→하한 미만 OK, 상한 이상 NG, 사이 REVIEW; 잘못된 입력/모델 실패 ERROR. 임계값은 val에서 정하고 동결. REVIEW/ERROR 별도 집계 및 coverage 보고. TP/FP/FN/TN 및 precision/recall/F1, 미검률·오검률, 분모 0 N/A. 파일 처리량은 웹캠 FPS가 아님.
학생용: 실행 notebook, 한국어 단계별 가이드, 빈칸·예측·결과 기록. 강사용: 정답·예비 로그·checkpoint는 별도 비공개 보관, 공개 repo에 정답/권리 미확인 자산 금지. AI: 요구→예측→생성→코드 읽기→테스트→수정→근거 설명; 개인 최소 1회 재실행. GPU 부족 시 승인 예비 결과 분석, 실제 학습으로 표시 금지.



## R02 구현 연결
E01~24 기존 표를 유지. E02/E15: core.manifest/fixed_test. E03~10/E16~19: train.py 및 actual_colab.ipynb (권리 승인 후); synthetic_colab.ipynb는 독립 합성 S0/S1 대안으로만 활용. E11~14: 학생 가이드의 라벨/전처리 기록. E20: 자체 bbox_rule과 test_core (실제 BOLTS 미실행). E21~22: core.inspect_file 및 실제용 notebook의 이미지·판정 표시, Windows adapter는 설계만. E23~24: 학생·AI 가이드 및 강사 운영 가이드. 상세 실습은 [학생 가이드](p05_lab/student/GUIDE_KO.md), [강사 운영](p05_lab/instructor/OPERATIONS_KO.md). 시험 정답과 실제 예비 checkpoint는 공개하지 않음.
