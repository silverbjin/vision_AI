# P12 — 라벨링 및 분류

Day 2 / NCS - / E12 / R01 24–25 / R03 68–73

50분: 문제·예측/개념/시연/실습/피드백 = 5/10/10/20/5분

## 학습 목표

원본 파일은 보존하고 라벨 변경과 이유를 추적한다. E12 변경 전후·근거. 실제 데이터 라벨링 NOT_RUN.

## P12-S01 라벨을 바꾸면 어떤 기록이 필요한가?

원본 파일은 보존하고 라벨 변경과 이유를 추적한다.

- 원본 — 파일 hash

- Label — OK/NG

- 계보 — 변경자·근거

예측: 라벨을 바꾸면 어떤 기록이 필요한가?

## P12-S02 라벨링과 분류의 관계

핵심 개념과 검사 설계에서의 역할

- 원본 — 이미지 보존

- 변경 — train/val 라벨

- Test — 잠금 유지

원본 파일은 보존하고 라벨 변경과 이유를 추적한다.

## P12-S03 라벨 변경 이력

교육용 개념 도식 및 예시. 실제 제조 모델 결과와 구분한다.

- v0 — train 샘플 OK

- 검토 — 기준 위반 발견(가상)

- v1 — NG 및 근거

- 검증 — 변경표·test 고정

각 단계의 입력과 출력, 검증 조건을 구별한다.

## P12-S04 시연: 라벨링 및 분류

기존 코드의 설명용 발췌 또는 자체 예시 (단독 실행용 아님)

```python

# 가상 변경 기록
change = {'split': 'train',
          'before': 'OK', 'after': 'NG',
          'reason': '기준 재검토'}
print(change['split'])

```

- 교육용 예시

- 실제 원본 수정 금지

- test 변경 금지

실제 실행은 기존 검증된 워크북의 안내를 따른다.

## P12-S05 팀 실습: 라벨링 및 분류

20분 기본 활동 (2~3인 팀)

### 기본 학습·실습

1. CPU 합성 manifest 확인

2. 변경 전후 라벨 표 작성

3. 그룹·해시·근거 기록

### 선택 심화

- 검사자 두 명 불일치 처리

- 데이터 계보 감사 방식

E12 제출. 가상·합성·실제 관측 및 실행 상태 구분.

## P12-S06 라벨 변경은 증거와 함께

결과 해석과 제출물 확인

- 원본 — 보존

- 변경 — train/val 범위

- test — 고정

E12 변경 전후·근거. 실제 데이터 라벨링 NOT_RUN.

## 실행 경로와 대체 운영

[CPU Colab](../../p07_lab/cpu_workshop_colab.ipynb)에서 Run all. 로컬 대체: 저장소 루트에서 `python docs/2027_vision_ai_24h/p07_lab/cpu_workshop.py`. 필요한 Pillow 환경은 기존 가이드 참고. GPU 미배정/실행 불가 시 기존 증거를 분석하고 신규 실행 NOT_RUN으로 기록.

## 제출과 검증

E12: 팀/개인 ID, 입력·예측·관측/미실행, 근거/해석, AI 사용 및 검증, 상태(PASS/FAIL/NOT_RUN/HOLD). 기본 완료 후 심화 선택, 미수행 감점 없음. 기존 실제 제조 학습·독립 평가 NOT_RUN, 원본/권리/그룹 HOLD, 공식 평가 HOLD, Windows 제외 NOT_RUN.

## 출처

- [P08_DAY2_LECTURE_KO.md](../../P08_DAY2_LECTURE_KO.md)

- [P04_SESSION_PLAN_KO.md](../../P04_SESSION_PLAN_KO.md)

- [P07_STUDENT_LAB_GUIDE_KO.md](../../P07_STUDENT_LAB_GUIDE_KO.md)

- [p07_lab/cpu_workshop.py](../../p07_lab/cpu_workshop.py)

- [p07_lab/cpu_workshop_colab.ipynb](../../p07_lab/cpu_workshop_colab.ipynb)

- [p05_lab/core.py](../../p05_lab/core.py)
