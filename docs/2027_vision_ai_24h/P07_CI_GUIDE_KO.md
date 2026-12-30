# P07 학생용 CI 검수 가이드
CI 위치: vision_AI /.github/workflows/p07-course-ci.yml. push/PR 자동 검수(CPU). contents: read, checkout persist-credentials false, timeout 10분. Python 3.12 + Pillow 범위 의존성. Instructor에 workflow 복사하지 않음.
- 정적: 24교시/24증거/시간/NCS 10+14/3 notebook JSON·Python AST, P07 폴더 확장자 검사. 권리·비밀정보 완전 감사는 아니므로 수동 검수 별도.
- P05 unit regression 5건: manifest, 판정·지표, bbox, 파일 오류. CPU 대체 워크숍: 자체 fixture, 테스트 변경 거부, mock 점수. 
- 실제 제조 학습/성능, Windows, 유료 서비스, 사전학습 weights 다운로드, 공식 평가 시험은 CI 범위 제외. CPU CI와 P05/P06 HOLD 독립.
- 로컬 동일 명령: python docs/2027_vision_ai_24h/p07_qa/validate_p07.py ; (cd docs/2027_vision_ai_24h/p05_lab && python -m unittest -v test_core) ; python docs/2027_vision_ai_24h/p07_lab/cpu_workshop.py
- GitHub Actions 결과는 정확한 workflow SHA 및 run/job conclusion 관측 후 PASS/FAIL 판정; 미조회/미생성은 NOT_RUN, 실행 중은 결과 미확정. 최종 인수 후 승인 SHA 및 이관 원장에 기록.
