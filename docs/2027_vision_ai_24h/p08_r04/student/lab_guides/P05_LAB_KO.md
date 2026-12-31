# P05 — 초기 학습과 손실 (E05)
Day 1 · GPU · NCS N4 · 기존 시간 배정 5/10/5/25/5분 + 공식 평가 대기 슬롯 0분
## 목표와 사전 준비
logits에 softmax를 적용한 정답 확률이 높을수록 cross entropy가 작아진다. PyTorch CE는 logits를 직접 받는다.
기존 R03 학생 자료: [교시 본문](../../../p08_r03/full/P05_STUDENT_KO.md). [실험 HTML](../simulations/Vision_AI_Interactive_Lab_KO_R01.html). 모델/브라우저 검수 범위는 [증거](../../qa/simulation_qa.json) 참조.
## 기본 실습 (25분 내 목표; 강사 실측 NOT_RUN)
1. **예측**: p .7→.2에서 손실 변화, SIM06 기울기. 실험 전에 예상 수치 또는 분류 결과를 적으세요.
2. **실행**: 저장소에서 승인된 후보 커밋을 checkout 후 실행 (Linux/Colab CPU):
```bash
cd docs/2027_vision_ai_24h
python p07_lab/cpu_workshop.py
```
Pillow가 없는 환경에서는 무료 Colab 기본 환경을 사용하고 import 여부를 확인합니다. 기존 CPU fixture는 실제 신경망 추론이 아닙니다.
GPU 학습은 기존 synthetic_colab.ipynb의 권리 없는 자체 합성 smoke 경로만; 제조 경로 실행 금지. 신규 실제 Colab 실행 NOT_RUN.
3. **탐구**: SIM07에서 기본값 실행 후 한 변수만 바꾸고 결과를 비교하세요. 코드 입력과 변수 의미를 다음 예제와 대조하세요.
```python
import math; loss=-math.log(.7)
```
4. **검증**: 입력값, 실제 표시된 값, 분모/단위/shape 등 의미를 기록하고 예상이 다르면 한 변수씩 원인을 고립합니다.
5. **복구**: 이전 입력으로 초기화 후 결과를 확인합니다. GPU/다운로드가 실패하면 자체 가상 SIM 또는 CPU fixture로 전환하며 원래 실습을 PASS로 기록하지 않습니다.
## 선택 심화
loss 감소가 val 성능 증가를 보장하지 않는다. 반례 하나를 설계하고 왜 단순 모델 성공으로 판단할 수 없는지 설명하세요.
## AI 튜터
“P05의 학습 손실을 공부 중입니다. 제가 입력한 값과 관측 결과를 기준으로 첫 힌트만 주세요. 단위와 경계 조건을 검증하겠습니다.”
AI 답 자체가 실행 증거는 아닙니다. 실제 결과를 [기록](../workbooks/AI_TUTOR_GUIDE_KO.md)에 남기세요.
## E05 제출
예측 / 실제 관측(또는 NOT_RUN) / 변경 변수 / 중간값 / 에러 및 복구 / 해석 / 출처·scope / 개인 설명. 기존 학생 강의록과 P07 CPU 워크숍을 재사용. 실제 제조 권리/그룹 HOLD.
