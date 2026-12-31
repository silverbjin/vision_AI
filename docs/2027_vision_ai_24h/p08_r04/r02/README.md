# P08-R04-R02 — 교육 품질 개선 후보 (HOLD)

기준 SHA 9404f6feb0b279b0dcd96dd5ff90abda0ac0678c의 R04-R01 원본에 덧붙이는 별도 후보. 24교시·145장, 일차별 49장 × 3 유지. 가상 CPU 계산·수치 실험이며 P05 제조 학습 및 검사 검증을 대체하지 않는다.

- [기준 분석](audit/R02_P00_BASELINE_REPORT_KO.md)
- [파일럿 교시 검수](qa/R02_P01_PILOT_QA_KO.md)
- [메커니즘 가이드](R02_P02_MECHANISM_GUIDE_KO.md)
- [실행용 사례](cases.json) 및 [Python](examples/run_examples.py)
- [통합 PPTX](student/lectures/P08_R04_R02_24_PERIODS_KO.pptx), [Day1](student/lectures/P08_R04_R02_DAY1_KO.pptx), [Day2](student/lectures/P08_R04_R02_DAY2_KO.pptx), [Day3](student/lectures/P08_R04_R02_DAY3_KO.pptx), [Pilot](student/lectures/P08_R04_R02_PILOT_KO.pptx)
- [시뮬레이션](student/simulations/Vision_AI_Interactive_Lab_KO_R02.html) — 다운로드해 오프라인 열기
- [워크북/AI 튜터](student/workbooks/R02_MUTATION_WORKBOOK_KO.md)
- [추적표](audit/R02_P05_TRACEABILITY_MATRIX.csv), [교육 평가](qa/R02_P06_EDUCATIONAL_QA_KO.md), [기술 검수](qa/R02_P06_TECHNICAL_QA.json), [렌더 검수](qa/R02_P06_RENDERING_QA.json)
- [운영](rehearsal/R02_P07_REHEARSAL_REPORT_KO.md), [인수](audit/R02_P08_ACCEPTANCE_REPORT_KO.md), [잔여](audit/R02_P08_REMAINING_WORK_KO.md)

Python 3 및 Node(검수만)로 R02 루트에서 실행:
```bash
python examples/run_examples.py P05
python qa/test_examples.py
node qa/test_simulation_regression.mjs
python qa/validate_candidate.py
```
HTML 직접 실행은 브라우저만 필요. GitHub Actions에서 실제 오프라인 UI 검수를 수행한다. 이전 R01 실습 및 근거는 별도 유지(변경 없음). 학생 공개 적격 후보만 이 브랜치에 게시, 강사용 정답/기관 시험 비공개, main/tag/강사용 이관 없음.
