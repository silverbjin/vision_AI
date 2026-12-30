# P03 — 환경·입력 형식

Day 1 / NCS N2 / E03 / R01 6–7 / R03 14–19

50분: 문제·예측/개념/시연/실습/피드백 = 5/10/10/20/5분

## 학습 목표

빨간 물체를 파란 물체로 읽는 경우 모델 입력이 달라진다. GPU 존재만으로 제조 학습 승인이 되지 않는다.

## P03-S01 색상 채널이 뒤바뀌면?

빨간 물체를 파란 물체로 읽는 경우 모델 입력이 달라진다.

- PIL — RGB

- OpenCV — BGR 입력

- 모델 — 학습과 같은 입력 필요

예측: 색상 채널이 뒤바뀌면?

## P03-S02 입력의 세 가지 계약

핵심 개념과 검사 설계에서의 역할

- 크기 — 224×224

- 채널 — RGB, CHW

- 수치 — float, 학습 정규화

빨간 물체를 파란 물체로 읽는 경우 모델 입력이 달라진다.

## P03-S03 이미지에서 모델 텐서까지

교육용 개념 도식 및 예시. 실제 제조 모델 결과와 구분한다.

- Decode — PIL RGB

- Resize — 224×224

- ToTensor — CHW float

- Normalize — 채널별 평균·표준편차

각 단계의 입력과 출력, 검증 조건을 구별한다.

## P03-S04 시연: 환경·입력 형식

기존 코드의 설명용 발췌 또는 자체 예시 (단독 실행용 아님)

```python

import torch
print(torch.__version__)
print(torch.cuda.is_available())
# 워크북 image 출력 확인

```

- CUDA 상태 확인

- PIL mode/size와 tensor shape 구분

- 미배정은 NOT_RUN

실제 실행은 기존 검증된 워크북의 안내를 따른다.

## P03-S05 팀 실습: 환경·입력 형식

20분 기본 활동 (2~3인 팀)

### 기본 학습·실습

1. Colab 환경 출력 기록

2. CPU 워크북 image 항목 확인

3. 입력 규격과 권리 HOLD 표시

### 선택 심화

- BGR/RGB 전환 설명

- 종횡비 왜곡 가설

E03 제출. 가상·합성·실제 관측 및 실행 상태 구분.

## P03-S06 환경과 입력 형식 확인

결과 해석과 제출물 확인

- 환경 — GPU 가용 여부

- 이미지 — RGB 32×24에서 224×224

- 권리 — 원본·가중치 HOLD

GPU 존재만으로 제조 학습 승인이 되지 않는다.

## 실행 경로와 대체 운영

[CPU Colab](../../p07_lab/cpu_workshop_colab.ipynb)에서 Run all. 로컬 대체: 저장소 루트에서 `python docs/2027_vision_ai_24h/p07_lab/cpu_workshop.py`. 필요한 Pillow 환경은 기존 가이드 참고. GPU 미배정/실행 불가 시 기존 증거를 분석하고 신규 실행 NOT_RUN으로 기록.

## 제출과 검증

E03: 팀/개인 ID, 입력·예측·관측/미실행, 근거/해석, AI 사용 및 검증, 상태(PASS/FAIL/NOT_RUN/HOLD). 기본 완료 후 심화 선택, 미수행 감점 없음. 기존 실제 제조 학습·독립 평가 NOT_RUN, 원본/권리/그룹 HOLD, 공식 평가 HOLD, Windows 제외 NOT_RUN.

## 출처

- [P08_DAY1_LECTURE_KO.md](../../P08_DAY1_LECTURE_KO.md)

- [P04_SESSION_PLAN_KO.md](../../P04_SESSION_PLAN_KO.md)

- [P07_STUDENT_LAB_GUIDE_KO.md](../../P07_STUDENT_LAB_GUIDE_KO.md)

- [p07_lab/cpu_workshop.py](../../p07_lab/cpu_workshop.py)

- [p07_lab/cpu_workshop_colab.ipynb](../../p07_lab/cpu_workshop_colab.ipynb)

- [p05_lab/core.py](../../p05_lab/core.py)
