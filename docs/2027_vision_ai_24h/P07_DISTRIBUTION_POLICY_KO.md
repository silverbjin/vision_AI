# P07 저장소 분리·이관 정책 R01
| 저장소 | 접근 | 역할 |
|---|---|---|
| https://github.com/silverbjin/vision_AI | public | 학생용 자산, 공개 허용 설계 문서, CI 및 검수 기준 |
| https://github.com/silverbjin/vision_AI_Instructor | private (확인) | 강사용 핵심 자산·운영 자료. CI 별도 구축 금지 |
강사용은 빈 저장소를 확인 후 README 초기화만 수행. 전체 계획 인수(P05/P06 HOLD 해제 또는 승인 범위 변경) 전 핵심 자산 이관 금지.
## 이관 절차
1. 최종 학생용 SHA 고정 및 CI 결과/실행 증거 검토. main 병합은 인수 승인 후 진행.
2. allowlist 단위로 검증된 코드·notebook·가이드·강의록·원장 복사. 학생용 이력 전체를 무조건 mirror하지 않는다. 권리 미확인 원본/weight, 개인정보, 비밀키 및 시험 답안은 공개 repo에 절대 금지.
3. 강사용 비공개 문항은 별도 승인된 자료만 강사용 repo로 복사. 현재 개인 저장 유지. 권리 HOLD 자산은 비공개 저장소에도 이관 금지.
4. 원본 student SHA, 상대경로, SHA256, 대상 commit, 검수/권리 상태, 복사일, 담당자 기록. 이관 후 파일 해시와 허용 목록 비교. Instructor repo에는 workflow 복사 금지; 검수 기준과 CI 링크만 이관한다.
5. 학생용 배포본이 바뀌면 다시 검수한 SHA 단위로 반영. 강사용 정답·개인정보가 학생용 commit에 역유입되지 않도록 별도 변경 원장.
## 공개 후보 목록(최종 승인 전)
P07 일차별 MD·학생 가이드·CPU 워크북, P05 core/train/Windows 설계/학생 notebook·가이드 및 테스트, NCS 평가 청사진·형성평가. 기관 원본 PDF·실제 데이터·weights·시험 문제/정답·개인 식별·private URL 제외. 권리 확인된 것만 배포.
