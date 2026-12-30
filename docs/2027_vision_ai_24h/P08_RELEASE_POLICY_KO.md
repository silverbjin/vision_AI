# 최종 배포 및 강사용 이관 게이트 R01
학생: silverbjin/vision_AI (CI 전용). 강사: silverbjin/vision_AI_Instructor (private, README만 초기화). P07 정책 계승.
## 공개 허용 후보
- P08 자체 제작 Markdown 및 PPTX(수치 가정 명시, 외부 이미지/weight/데이터/시험 정답 없음), P07 공개 강의록/학생 가이드/CPU 합성 워크북.
- P05 코드, 학생 notebook 및 가이드: 검수·권리 확인 이후 허용. 실제 원본과 checkpoint는 별도 확인.
- 평가 청사진 및 형성평가 가이드: 공식 시험 문제/답안·채점자 개인정보 제외.
## 최종 이관 후보
- 승인 학생용 SHA의 핵심 코드, Markdown, PPTX, 실습 notebook, 확인된 증거, 허용된 강사 해설.
- 비공개 공식 시험/답안은 승인 후 강사 저장소로만 별도 이관. 권리 미확인 자산은 양쪽 모두 금지.
## 절차
1. P05, P06, P07, P08 gate PASS, 교시 시간 리허설 PASS, 학생 CI PASS, 공개 allowlist 최종 승인 확인.
2. 고정 SHA의 허용 파일만 선별, 파일 SHA256·권리·출처·검수 증거 기록. 전체 git 이력 mirror 금지.
3. PR #5~#7 및 P08 stacked PR 순차 검토/병합, 최종 main SHA의 CI 확인. 인수 승인 후 release tag.
4. 승인된 파일을 private 강사 repo에 복사하고 SHA256 비교. 워크플로우와 비밀키, 계정 URL 복사 금지. Instructor CI 없음.
5. 강사용 비공개 파일 역유입 검사. 이관 commit과 release SHA 연결.
현재 후보 목록이며 최종 허용/배포 아님. main 병합/태그/핵심 이관 모두 NOT_RUN.
