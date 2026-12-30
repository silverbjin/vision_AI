# P08 권리 및 실제 모델 실행 게이트
기준: P03_SOURCE_LICENSE_LEDGER_KO.md 및 P05_EXECUTION_EVIDENCE_KO.md. 공개 페이지 재확인 2026-12-30. 공개 라이선스 표시와 실제 기관 사용/파생 모델 재배포 권리를 분리한다.
| 자산 | 직접 재확인 근거 | 남은 확인 | 상태 |
|---|---|---|---|
| VisA candle | [AWS 공개 데이터 등록](https://registry.opendata.aws/visa/)의 CC BY 4.0 및 공식 VisA_20220922.tar 경로 | 실제 원본 SHA256, candle의 객체/촬영 그룹 근거, 데이터 출처 표시/가공 이력, 기관 반입 승인 | 데이터 공개 조건 확인 PASS; 취득·그룹 HOLD |
| MobileNetV3-Small 초기 weight | [Torchvision 공식 모델 문서](https://docs.pytorch.org/vision/main/models.html): 모델 학습 데이터에서 유래한 개별 조건 확인 책임 | P03 W01 공식 checkpoint hash 대조, 정확한 버전/사용권 및 파생 배포 조건 확인 | HOLD |
| BOLTS v1 | [P03 지정 후보](https://universe.roboflow.com/fastener-urest/bolts-v5qf3): 340 이미지 및 CC BY 4.0 표시, screw/nut/bolt/washer/lockwasher 표시 | 원본 다운로드·버전·원출처 허락 및 기존 교육 자산과 클래스/해시 일치 확인; 다른 이름의 BOLTS 자료와 혼동 금지 | HOLD |
| YOLO11s | [Ultralytics 권리 안내](https://www.ultralytics.com/license): AGPL 또는 Enterprise 조건 안내, 모델·학습 코드 관련 범위 명시 | 기관 교육 환경 및 비공개 강사용 저장소에 적용되는 조건 확인; P03 W02 hash 대조 | HOLD |
공개 조건은 공급자 표시를 확인한 것으로 법률 결론이 아니다. 원본·모델·실제 로그는 권리 확인 없이는 공개/이관 금지.
## 실제 검증 순서
1. 승인된 공식 데이터 및 weight 정확한 버전/해시/권리 근거를 승인 기록에 입력. 출처/기존 자산 동일성 없는 경우 중단.
2. 원본 제품/촬영 그룹 근거로 v0 train/val/test 작성. 중복/누수 및 파일 hash 확인, test를 고정한다. 그룹 증거가 없으면 임의로 파일명 그룹을 발명하지 않는다.
3. 무료 Colab T4/GPU 런타임 확인, P05 actual_colab.ipynb와 train.py의 승인 경로 설정. M0 목표 20분, M1 15분 이내는 실측 목표일 뿐 보장 아님. M1은 LR만 변경; M2 가능 시 v1만 변경.
4. val로 모델/threshold 고정 후 test 독립 평가. coverage, TP/TN/FP/FN, REVIEW, ERROR, 분모 0은 N/A. 파일 UI 실행과 오류 검증. 웹캠 FPS 실측은 Windows 제외로 NOT_RUN.
5. BOLTS 후보 승인 후 동일성 검증, bbox/수량 규칙과 실제 YOLO 추론을 구분. Colab의 실제 모델 검증을 기록하고 허용된 증거만 게시한다.
현재 실제 M0/M1/M2·BOLTS NOT_RUN, P05 HOLD. 기존 합성 실행 PASS/자동 판정 coverage 0 FAIL을 보존. 합성 실험 재실행으로 실제 게이트를 해제하지 않는다.


## P08-R02 신규 실측 갱신
VisA 공식 아카이브 전체 SHA256 및 candle 1,100/1,100 일치/주석 대조 PASS, 바이트 동일 교차 split 0. MobileNetV3-Small 공식 checkpoint SHA P03 일치 PASS(사용권 별개). 실제 annotation과 split CSV에 제품/촬영 group ID 없음: HOLD. weight 사용권 및 기관 반입 조건 HOLD. 실제 학습/평가 NOT_RUN. [검수 보고서](P08_R02_PROVENANCE_REPORT_KO.md), [관측 원장](p08_qa/visa_provenance_observed.json). P05/P08 인수 및 최종 배포 HOLD 유지.
