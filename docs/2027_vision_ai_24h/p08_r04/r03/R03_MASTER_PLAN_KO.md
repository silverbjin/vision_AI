# P08-R04-R03 — PEDAGOGICAL_DEPTH_AND_PRACTICAL_MODEL_VALIDATION
## 기준 및 불변 조건
PR #9 open/draft, branch docs/p08-r04-education-quality-r01, 기준 77db7ac6ce271d2ecf548ea5366b5fb2593e3ee4. R02 manifest 63개 항목, 기존 R02 불변. main 병합, tag, instructor 이관 금지. 데이터/가중치 권리 및 물리 그룹 HOLD, 제조 M0/M1/M2/독립평가/파일검사/BOLTS 실제 NOT_RUN, 합성 유효성 FAIL, 기관 기준 HOLD, Windows 실제 제외/NOT_RUN, 리허설 NOT_RUN 보존. 합성 CPU 실험이 제조 성능은 아니다.
## 목표
24교시·50분+10분, 기존 NCS/기관 슬롯 유지. 145장·49장×3, 23 SIM 이상, 18 실제 프레임워크 실습/18 실제 코드 변형 후보, 기본/선택 심화, E01~24. R02 72.19 작성자 평가 기준 85 목표, 배점/산식/5점 독립 검증 조건 불변(작성자 평가만으로 85를 달성할 수 없음). 독립 평가 부재 시 HOLD.
## 단계 및 Gate
|단계|작업|산출물|완료 근거|
|---|---|---|---|
|P00|실제 PR/원장/자산/격차/영향 분석|audit/R03_P00_*|SHA 및 점수 재산출, Gate snapshot|
|P01|P04/P05/P17/P20 파일럿, 손계산→실제 API→관측→오류|pilot 보고서, 파일럿 실습|CPU runtime 및 모델 검증, 범위 분리|
|P02|24교시 강사용 심화: 왜/정의/내부/수식/코드/실험/한계/질문|강사용 비공개 가이드; 학생 공개 메커니즘 가이드|24교시 매핑, 기술 출처, 정답 보호|
|P03|18 LAB 후보, Tensor·전처리·CNN·MobileNetV3 weights=None·활성화·SE·autograd·CE·SGD·freeze·BN·checkpoint·group·metrics·IoU/NMS·검사|labs, tests, 실행 가이드|CPU torch/torchvision 실제 버전/출력/검수; 불가 NOT_RUN|
|P04|기존 SIM01~23 유지, step/code state 동기화, 예측·검증·내보내기|오프라인 HTML 및 browser tests|모델 수치/전체 JS parse/실제 browser 별도|
|P05|18 코드 변형 후보, 정상·오류·복구와 가설·힌트 2단계|학생 워크북/비공개 답|실제 오류 또는 불변식 위반 확인; 단순 변경 구분|
|P06|기존 S01~06, 145/49×3, 추적성|PPTX+source 또는 미완료 명시, trace|재열기, 전체 렌더, text/pixel/원본 크기 검수 구분|
|P07|동일 100점 루브릭(15/15/15/10/10/10/10/10/5), 독립 검토 구분|QA/점수/회귀|기존 기준, 실제 Evidence, 85 미달 HOLD|
|P08|기존 시간표 및 W01/W02 HOLD, fallback|운영표, 리허설 보고|50분 합계, 실측 vs 추정 분리|
|P09|allowlist, sha256, gates, PR CI|release manifest, evidence index, acceptance|후보만 게시; 최종 HOLD|
## 실행 정책
P00→P01→P02→P03→P04→P05→P06→P07→P08→P09. 환경 접근 불가 시 해당 단계 NOT_RUN/HOLD, 다른 작업 계속. CPU 실험 자체 생성 tensor/임의 초기값(외부 weights 없음); Colab은 무료만, 실제 접근 및 승인 충족 시. Windows 실제 실행 제외 유지. 실행 증거에는 입력 SHA, 명령, 버전, 결과, 범위. 학생 공개 후보만 PR; 강사용 해설과 Mutation 정답 비공개. 최초 오류 이력 보존, 회귀 검수. 독립 교육 평가와 실제 강사·학습자 리허설은 제작자/자동 검수와 다름.
## 설계 보정
앞선 계획의 목표 항목 합계는 87이 아니라 87점(14+13+13+8.5+8.5+9+8+8.5+4.5=87). P05의 손계산은 기존 X05 [0,2w] 고정: w=0, x=2, target=1, LR=.1 → grad=-1, w=.1, loss≈.598139. [-w,w]도 같은 확률이지만 기존 표기와 일치시키기 위해 [0,2w] 사용. 증거가 없는 목표는 성취로 표시하지 않는다.
