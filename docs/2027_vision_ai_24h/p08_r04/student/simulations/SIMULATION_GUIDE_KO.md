# R04 인터랙티브 실험 가이드
같은 폴더의 HTML 파일을 PC에 저장하고 브라우저로 직접 엽니다. 설치·CDN 없이 계산하는 자체 가상/합성 예제입니다.
1. 실험을 선택하고 초급 모드에서 기본값을 확인합니다.
2. 실행 전 예측을 적고 변수 한 개만 바꿉니다.
3. 계산 및 기록을 누르고 숫자·시각화·ERROR를 비교합니다.
4. 해석을 입력한 뒤 다른 실험을 선택하기 전에 JSON을 내보냅니다. 초기화는 기록 삭제 여부를 구분합니다.
5. 중급은 변화 전후를 비교, 고급은 경계 조건과 현장 적용 한계를 설명합니다.
수식과 결과는 동일 예제의 값에 한함. SIM10/18은 가상, SIM12는 반전 좌표, SIM05는 1픽셀 채널 계산. SIM14는 R04 가상 정책(lo=hi 허용), P05 실제 코드는 lo<hi. 제조 추론 및 학습 실측 아님.
모델 18개 Node 계산 검수 PASS. 현재 Linux Chromium 실행 파일 부재로 브라우저 상호작용 검수 NOT_RUN. 실제 브라우저 재검수 명령: `python qa/test_simulations.py` (Playwright, 정상 Chromium 필요).

후속 실행: GitHub Actions Chromium 151.0.7922.34 오프라인 실제 검수 18/18 PASS (입력·실행·결과·초기화·JSON, 외부 요청 0, pageerror 0). 과거 로컬 NOT_RUN은 보존. 키보드 접근성·원본크기 인간 검토는 NOT_RUN. [신규 근거](../../qa/simulation_browser_evidence.json).
