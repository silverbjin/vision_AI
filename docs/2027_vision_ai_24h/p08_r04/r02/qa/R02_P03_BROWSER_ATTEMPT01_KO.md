# Browser CI 1차 FAIL (이력 보존)
commit 857b2f6824b1ef4747aa69956657c0499eb24bf3 / workflow run 52892833561 / job 163748768325. 기존 R01 UI 검수 18/18 PASS, R02 UI 실패: SIM option 23개 assertion 실패. 실제 원인: SIM19 formula 문자열 안의 ASCII apostrophe가 JS string을 조기 종료시켜 UI script 전체 parse SyntaxError. 모델 script만 검수한 기존 테스트는 이 결함을 놓쳤다. 
수정: w′(Unicode prime)으로 표기 교정, 모델 분리 테스트에 전체 script parse 검수 추가. Python/JS 계산 및 전체 syntax 테스트 PASS. 실제 브라우저 재검수 CI 필요. 최초 FAIL은 삭제하지 않는다.
