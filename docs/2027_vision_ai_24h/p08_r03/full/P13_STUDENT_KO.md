# P13 — 이미지 전처리

Day 2 / NCS - / E13 / R01 26–27 / R03 74–79

50분: 문제·예측/개념/시연/실습/피드백 = 5/10/10/20/5분

## 학습 목표

단순 resize는 종횡비를 바꾸며 결함의 형태가 달라질 수 있다. E13 shape, mode, 왜곡 관찰. 실제 학습은 resize 계약을 유지.

## P13-S01 직사각형 이미지를 정사각형으로 바꾸면?

단순 resize는 종횡비를 바꾸며 결함의 형태가 달라질 수 있다.

- 원본 — 32×24

- Resize — 224×224

- Letterbox — 비율 보존·여백

예측: 직사각형 이미지를 정사각형으로 바꾸면?

## P13-S02 전처리 규격의 역할

핵심 개념과 검사 설계에서의 역할

- RGB — 채널 순서

- ROI — 검사 영역

- Normalize — 학습과 추론 일치

단순 resize는 종횡비를 바꾸며 결함의 형태가 달라질 수 있다.

## P13-S03 크기 변환 비교

교육용 개념 도식 및 예시. 실제 제조 모델 결과와 구분한다.

- 원본 — 32×24 (4:3)

- Resize — 224×224 (1:1)

- Letterbox — 224×168 + 여백

- 계약 — 학습과 동일

각 단계의 입력과 출력, 검증 조건을 구별한다.

## P13-S04 시연: 이미지 전처리

기존 코드의 설명용 발췌 또는 자체 예시 (단독 실행용 아님)

```python

with Image.open(path) as im:
    print(im.mode, im.size)
    resized = im.resize((224,224))
    print(resized.size)

```

- PIL 기존 notebook 변수 확인

- 원본 불변

- 크기 출력

실제 실행은 기존 검증된 워크북의 안내를 따른다.

## P13-S05 팀 실습: 이미지 전처리

20분 기본 활동 (2~3인 팀)

### 기본 학습·실습

1. 워크북 image 결과 확인

2. 원본·224×224 크기 비교

3. 왜곡의 영향 설명

### 선택 심화

- 비율 보존과 padding의 영향

- ROI 누락 사례 검토

E13 제출. 가상·합성·실제 관측 및 실행 상태 구분.

## P13-S06 입력 규격을 비교

결과 해석과 제출물 확인

- 기존 fixture — RGB, 32×24

- 결과 — 224×224

- 실제 모델 — NOT_RUN

E13 shape, mode, 왜곡 관찰. 실제 학습은 resize 계약을 유지.

## 실행 경로와 대체 운영

[CPU Colab](../../p07_lab/cpu_workshop_colab.ipynb)에서 Run all. 로컬 대체: 저장소 루트에서 `python docs/2027_vision_ai_24h/p07_lab/cpu_workshop.py`. 필요한 Pillow 환경은 기존 가이드 참고. GPU 미배정/실행 불가 시 기존 증거를 분석하고 신규 실행 NOT_RUN으로 기록.

## 제출과 검증

E13: 팀/개인 ID, 입력·예측·관측/미실행, 근거/해석, AI 사용 및 검증, 상태(PASS/FAIL/NOT_RUN/HOLD). 기본 완료 후 심화 선택, 미수행 감점 없음. 기존 실제 제조 학습·독립 평가 NOT_RUN, 원본/권리/그룹 HOLD, 공식 평가 HOLD, Windows 제외 NOT_RUN.

## 출처

- [P08_DAY2_LECTURE_KO.md](../../P08_DAY2_LECTURE_KO.md)

- [P04_SESSION_PLAN_KO.md](../../P04_SESSION_PLAN_KO.md)

- [P07_STUDENT_LAB_GUIDE_KO.md](../../P07_STUDENT_LAB_GUIDE_KO.md)

- [p07_lab/cpu_workshop.py](../../p07_lab/cpu_workshop.py)

- [p07_lab/cpu_workshop_colab.ipynb](../../p07_lab/cpu_workshop_colab.ipynb)

- [p05_lab/core.py](../../p05_lab/core.py)
