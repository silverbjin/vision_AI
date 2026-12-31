# 기술 및 회귀 검수
- 기준 형상 9404f6fe; 기존 공개 manifest 75/75 해시 일치, 기존 R01 수정 없음.
- SIM01~SIM18: 기존 18 literal + invalid 5 + disjoint IoU + NMS + 외부 의존성 정적 검수 PASS (Node). R02 24개 기준·변경·복구, Python/JS 비교 48 PASS; finite-difference gradient PASS.
- 4 PPTX 재열기/ZIP, geometry/package findings 0; 렌더 292, 본문 144 동일. 원본 크기 8장 파일럿 표본, 전체 145 축소 검토. 전체 원본 크기 전수/Native PowerPoint NOT_RUN.
- R01 CI와 원래 모델·합성·실습 실행 증거를 재사용; 기존 제조 모델/실제 GPU/Windows 불변. 신규 브라우저 UI CI 검수는 실제 job artifact 별도 기록.
- 교육 점수 72.19, 자기평가, 목표 미달 HOLD. 독립 교육 평가 및 실제 교시 리허설 NOT_RUN.
