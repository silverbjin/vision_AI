# P08-R04 교육 품질 개선 — 조건부 후보
[결정 원장](R04_DECISION_REGISTER_KO.md) · [A 진단](audit/R04_A_EDUCATIONAL_QUALITY_AUDIT_KO.md) · [C 시뮬레이터](student/simulations/Vision_AI_Interactive_Lab_KO_R01.html) · [실습 P01](student/lab_guides/P01_LAB_KO.md) · [AI 튜터](student/workbooks/AI_TUTOR_GUIDE_KO.md) · [F 실험](experiments/README.md) · [G 변경 제안](qa/slide_delta.json) · [H 리허설](rehearsal/R04_H_REHEARSAL_REPORT_KO.md) · [I 검수](qa/R04_I_ACCEPTANCE_KO.md).
학생용 공개 후보이며 제조 모델 및 기관 승인 HOLD, 브라우저 상호작용 PASS(추가 교육적 시각 검토 NOT_RUN)·Colab·PPTX 신규 제작·교시 실측 NOT_RUN. 강사·정답은 비공개 보관.
검수: Python 3, Node. `python -m unittest discover -s qa -p 'test_*.py'`, `node qa/test_simulation_model.mjs`, `python qa/validate_r04.py --stage I`. Strict release는 현재 gate 때문에 실패해야 정상. 

브라우저 실제 GitHub Actions 증거: [SIM01~18](qa/simulation_browser_evidence.json).

## R04-R01 후속 검토 (2026-12-31 KST)
위 문장은 초기 검수 이력이며 변경하지 않는다. 후속 작업에서 [145장 교육 품질 진단](audit/r01/R04_R01_EDUCATIONAL_QUALITY_KO.md)과 [실제 PPTX 4개](student/lectures/README.md)를 작성. [별도 검수 상태](qa/r01/R04_R01_STATUS_KO.md) · [실행 증거](qa/r01/pptx_verification.json). 최종 HOLD 및 원래 gate 원장 보존.
