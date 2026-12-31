# R04-R02 조건부 후보 인수 보고서
기준 PR #9 / 9404f6fe. P00 기준 분석, P01 4개 파일럿, P02 24 수치 사례/도식, P03 23 SIM, P04 24 가이드/Mutation/튜터, P05 145+49×3 PPTX 및 매핑, P06 수치·렌더·자기평가, P07 시간표·대체경로, P08 manifest/게이트를 별도 후보로 작성했다. R01 원본 보존. 
R03 61.29 → R01 66.94 → R02 72.19 (동일 기준 저자 자체평가, 목표 85 미달 HOLD; independent NOT_RUN). 24개 기준/변경/복구 + 48 Python·JS 일치 및 기존 SIM 회귀 PASS. PPTX 4/4 reopen, 292 렌더, 144 본문 pixel/text 일치. Pilot 별도 25장; 원본 크기 일부 검토, 전체 원본 크기/PowerPoint NOT_RUN. 로컬 실제 브라우저 NOT_RUN, CI job 증거 별도. 
학생용 공개 후보만 포함. 강사용 심화 및 Mutation 해설 ZIP은 사용자 비공개 파일로 별도 보관, 공개/강사용 저장소 이관 금지. P05 제조 권리/독립 그룹·가중치 HOLD, 실제 제조 M0/M1/M2 NOT_RUN, 합성 유효성 FAIL, 기관 기준 HOLD, Windows NOT_RUN 제외, 실제 교시 리허설 NOT_RUN 보존. 
최종 인수·학생 배포·main 병합·tag 금지. CI 성공은 후보 기술 검수만 의미한다. 

## CI 재검수 기록
최초 commit 857b2f68 R02 browser FAIL(문자열 quote) 이력 유지. 수정 3311468d: R03 workflow 및 R04 candidate/browser PASS. 실제 Chromium에서 24개 기준/변이/복구, 23개 direct SIM, export/reset/Enter PASS. [Evidence](../qa/R02_P03_CI_BROWSER_EVIDENCE.json). 테스트된 SHA의 실행 코드 변경 없이 증거와 원장만 후속 추가. 최종 HOLD 유지.
