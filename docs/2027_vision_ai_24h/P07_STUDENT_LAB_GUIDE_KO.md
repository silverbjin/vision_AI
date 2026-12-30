# P07 학생 실습 워크북 사용 가이드
현재는 조건부 초안. 실습 환경: 무료 Colab + Windows 11 Native 설계(실제 Windows 검증 제외). 2~3인 팀. 동일한 파일의 실제 실행 결과를 제출한다.
## 1. 우선 시작
- Colab에서 [CPU 대체 notebook](p07_lab/cpu_workshop_colab.ipynb)을 열고 Run all. GPU 불필요. 자체 이미지와 가상 점수만 사용. 그룹 누수, 고정 test, 입력, 경계값, 성능지표, bbox 수량 및 파일 오류 확인. 실제 Colab 실행 상태는 리허설 원장 참조.
- 로컬 또는 Colab 터미널에서 저장소 checkout 후 해당 경로에서 실행(아래 명령은 repository root 기준):
```bash
python -m pip install "Pillow>=10,<14"
python docs/2027_vision_ai_24h/p07_lab/cpu_workshop.py
python docs/2027_vision_ai_24h/p07_qa/validate_p07.py
```
예상: manifest 6행, group_leak REJECTED, changed_test REJECTED, 경계 OK/REVIEW/NG/ERROR, bbox OK/NG/NG, 파일 OK/REVIEW/NG/ERROR/ERROR. 로컬 실제 검증 기록과 대조. 가상 지표는 실측 제조 성능 아님.
## 2. GPU 실습(무료)
[P05 합성 Colab](p05_lab/student/synthetic_colab.ipynb): T4 배정 시 실행. S0/S1 학습 및 독립 평가, P05 관측 로그 보존. GPU 미배정 시 CPU 워크북/기존 로그 분석으로 전환, GPU 실행 NOT_RUN 기록. 
[P05 실제 제조 노트북](p05_lab/student/actual_colab.ipynb): 원본·그룹·weight 승인 후에만 실행. 현재 HOLD. 실제 M0/M1/M2 수행을 주장하지 않는다. 
## 3. 교시별 경로
[1일차 강의록](P07_DAY1_LECTURE_KO.md) / [2일차](P07_DAY2_LECTURE_KO.md) / [3일차](P07_DAY3_LECTURE_KO.md). CPU 경로 P02,12,13,15,17,18,20,21,22, GPU 경로 P05,09, 환경 P03; 나머지는 설계/보고/개인 설명 및 공식 평가 승인 대기. 기본 실습을 완료한 뒤 선택 심화.
## 4. 제출
E01~E24 중 해당 증거 ID / 팀·개인 식별 / 실행환경 / 명령 / 예상 / 실제 출력 / 상태 / 해석 / AI 사용·검증 근거. 개인 시험 답안은 GitHub 공개 금지. 
