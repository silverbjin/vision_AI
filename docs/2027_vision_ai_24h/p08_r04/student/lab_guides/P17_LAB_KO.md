# P17 — 혼동행렬·coverage (E17)
Day 3 · CPU · NCS - · 기존 시간 배정 5/15/10/15/5분 + 공식 평가 대기 슬롯 0분
## 목표와 사전 준비
NG를 positive로 두고 자동 판정 subset의 TP/FP/FN을 집계한다. 전체 시도 중 REVIEW/ERROR는 coverage를 낮춘다.
기존 R03 학생 자료: [교시 본문](../../../p08_r03/full/P17_STUDENT_KO.md). [실험 HTML](../simulations/Vision_AI_Interactive_Lab_KO_R01.html). 모델/브라우저 검수 범위는 [증거](../../qa/simulation_qa.json) 참조.
## 기본 실습 (15분 내 목표; 강사 실측 NOT_RUN)
1. **예측**: 16 REVIEW 및 0 자동판정에서 N/A 확인. 실험 전에 예상 수치 또는 분류 결과를 적으세요.
2. **실행**: 저장소에서 승인된 후보 커밋을 checkout 후 실행 (Linux/Colab CPU):
```bash
cd docs/2027_vision_ai_24h
python p07_lab/cpu_workshop.py
```
Pillow가 없는 환경에서는 무료 Colab 기본 환경을 사용하고 import 여부를 확인합니다. 기존 CPU fixture는 실제 신경망 추론이 아닙니다.
3. **탐구**: SIM13에서 기본값 실행 후 한 변수만 바꾸고 결과를 비교하세요. 코드 입력과 변수 의미를 다음 예제와 대조하세요.
```python
tp,fp,fn=3,1,2; precision=tp/(tp+fp)
```
4. **검증**: 입력값, 실제 표시된 값, 분모/단위/shape 등 의미를 기록하고 예상이 다르면 한 변수씩 원인을 고립합니다.
5. **복구**: 이전 입력으로 초기화 후 결과를 확인합니다. GPU/다운로드가 실패하면 자체 가상 SIM 또는 CPU fixture로 전환하며 원래 실습을 PASS로 기록하지 않습니다.
## 선택 심화
분모 0의 null은 0점과 다르며 conditional recall이 전체 불량 검출률은 아니다. 반례 하나를 설계하고 왜 단순 모델 성공으로 판단할 수 없는지 설명하세요.
## AI 튜터
“P17의 검사 지표을 공부 중입니다. 제가 입력한 값과 관측 결과를 기준으로 첫 힌트만 주세요. 단위와 경계 조건을 검증하겠습니다.”
AI 답 자체가 실행 증거는 아닙니다. 실제 결과를 [기록](../workbooks/AI_TUTOR_GUIDE_KO.md)에 남기세요.
## E17 제출
예측 / 실제 관측(또는 NOT_RUN) / 변경 변수 / 중간값 / 에러 및 복구 / 해석 / 출처·scope / 개인 설명. 기존 학생 강의록과 P07 CPU 워크숍을 재사용. 실제 제조 권리/그룹 HOLD.
