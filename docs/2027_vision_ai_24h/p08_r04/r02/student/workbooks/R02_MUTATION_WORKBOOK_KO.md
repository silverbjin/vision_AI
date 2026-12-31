# Mutation 및 AI 튜터 (선택 심화)

예측–관측–가설–진단–수정–회귀를 기록. 정상 명령과 변형 명령은 각 학생 가이드. 정답은 강사 배포.

- M01 / T01 / E01: [가이드](../lab_guides/P01_LAB_KO.md) — Nut 신뢰도만 변경하고 요구수량 판정을 비교
- M02 / T02 / E02: [가이드](../lab_guides/P02_LAB_KO.md) — leak=1에서 어느 split이 충돌하는지 찾기
- M03 / T03 / E03: [가이드](../lab_guides/P03_LAB_KO.md) — swap 한 번으로 채널 오류 재현
- M04 / T04 / E04: [가이드](../lab_guides/P04_LAB_KO.md) — stride=2에서 feature map 크기 예측; SIM05/09 심화
- M05 / T05 / E05: [가이드](../lab_guides/P05_LAB_KO.md) — LR만 변경해 다음 손실 관측; 갱신 전후 비교
- M06 / T06 / E06: [가이드](../lab_guides/P06_LAB_KO.md) — epoch 12와 비교하고 과적합 가능성 기록
- M07 / T07 / E07: [가이드](../lab_guides/P07_LAB_KO.md) — 같은 초기 x와 step에서 lr 1.2의 부호·크기 관찰
- M08 / T08 / E08: [가이드](../lab_guides/P08_LAB_KO.md) — freeze만 해제 후 차이를 기록; BN 상태 별도 설명
- M09 / T09 / E09: [가이드](../lab_guides/P09_LAB_KO.md) — lr=.5로 변경하고 동일 반복 비교
- M10 / T10 / E10: [가이드](../lab_guides/P10_LAB_KO.md) — score=.59 경계 비교 후 동결 필요성 설명
- M11 / T11 / E11: [가이드](../lab_guides/P11_LAB_KO.md) — shift=0으로 복구하고 촬영 통제 항목 작성
- M12 / T12 / E12: [가이드](../lab_guides/P12_LAB_KO.md) — map_swap=1에서 오류를 설명
- M13 / T13 / E13: [가이드](../lab_guides/P13_LAB_KO.md) — std=0에서 ERROR 확인, 원래 값 복구
- M14 / T14 / E14: [가이드](../lab_guides/P14_LAB_KO.md) — flip=0과 비교; 동일 반전 두 번으로 복원
- M15 / T15 / E15: [가이드](../lab_guides/P15_LAB_KO.md) — test_change=1에서 거부 근거 기록
- M16 / T16 / E16: [가이드](../lab_guides/P16_LAB_KO.md) — flip만 변경하고 실제 M1/M2 통제 체크리스트 작성
- M17 / T17 / E17: [가이드](../lab_guides/P17_LAB_KO.md) — review=5로 변경하고 precision과 coverage의 차이 관찰
- M18 / T18 / E18: [가이드](../lab_guides/P18_LAB_KO.md) — invalid=1로 변경하여 ERROR와 FN을 구별
- M19 / T19 / E19: [가이드](../lab_guides/P19_LAB_KO.md) — tp=1의 별도 가상 분모 변화와 비교 가능성 설명
- M20 / T20 / E20: [가이드](../lab_guides/P20_LAB_KO.md) — threshold만 낮추고 판정을 비교; SIM15/16 추가 탐구
- M21 / T21 / E21: [가이드](../lab_guides/P21_LAB_KO.md) — valid=0에서 ERROR를 관찰하고 처리 기준 기록
- M22 / T22 / E22: [가이드](../lab_guides/P22_LAB_KO.md) — infer만 80ms로 바꾸고 시간 합과 FPS 재계산
- M23 / T23 / E23: [가이드](../lab_guides/P23_LAB_KO.md) — noise만 제거하고 관측/가설/한계 표 작성
- M24 / T24 / E24: [가이드](../lab_guides/P24_LAB_KO.md) — score=.7 사례를 팀원이 각각 설명, 공식 시험 아님

## AI 튜터 규칙
AI에게: 정답이나 코드를 처음부터 주지 말고 나의 예측을 질문하세요. 1차는 개념과 관찰 현상, 2차는 변수/조건/분모를 제시하세요. 내가 제안한 수정과 재실행 결과를 설명했을 때만 최종 해설을 강사 확인 후 제공하세요. 공식 개인 시험에서는 AI 사용 금지.

## 자기검증
- [ ] 결과 예상·수식·코드 실제 실행
- [ ] 변경 전후 값·오류 원인 기록
- [ ] 원래 명령 회귀
- [ ] AI 제안과 실제 관측 분리
- [ ] 제조 성능으로 과장하지 않음
