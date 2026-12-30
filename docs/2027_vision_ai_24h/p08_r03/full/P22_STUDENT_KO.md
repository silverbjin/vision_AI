# P22 — 파일·카메라 입력과 사용자 화면

Day 3 / NCS - / E22 / R01 44–45 / R03 128–133

50분: 문제·예측/개념/시연/실습/피드백 = 5/10/10/20/5분

## 학습 목표

프레임 취득과 화면 표시가 추가되므로 동일한 측정이 아니다. E22 실행 환경과 상태를 기록한다. FPS 실측값 없음.

## P22-S01 파일 처리시간으로 웹캠 FPS를 알 수 있을까?

프레임 취득과 화면 표시가 추가되므로 동일한 측정이 아니다.

- 파일 — decode

- 웹캠 — capture

- 공통 — RGB·추론·판정

예측: 파일 처리시간으로 웹캠 FPS를 알 수 있을까?

## P22-S02 검사 화면에서 확인할 정보

핵심 개념과 검사 설계에서의 역할

- 입력 — 파일 또는 프레임

- 결과 — OK/NG/REVIEW/ERROR

- 시간 — 측정 범위 명시

프레임 취득과 화면 표시가 추가되므로 동일한 측정이 아니다.

## P22-S03 웹캠 검사 설계

교육용 개념 도식 및 예시. 실제 제조 모델 결과와 구분한다.

- Capture — BGR frame

- Convert — RGB

- Inference — 점수·판정

- Display — 상태와 종료

각 단계의 입력과 출력, 검증 조건을 구별한다.

## P22-S04 시연: 파일·카메라 입력과 사용자 화면

기존 코드의 설명용 발췌 또는 자체 예시 (단독 실행용 아님)

```python

# windows_webcam.py 발췌, 실행 제외
ok, frame = cap.read()
img = Image.fromarray(
    cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

```

- 취득 실패는 ERROR

- RGB 전환

- 화면 출력은 별도

실제 실행은 기존 검증된 워크북의 안내를 따른다.

## P22-S05 팀 실습: 파일·카메라 입력과 사용자 화면

20분 기본 활동 (2~3인 팀)

### 기본 학습·실습

1. CPU 파일 검사 화면/상태 관찰

2. Windows 코드 흐름 읽기

3. 실제 카메라 실행 제외

### 선택 심화

- 640×480 FPS 측정 계획

- 실패 프레임·지연 로그 설계

E22 제출. 가상·합성·실제 관측 및 실행 상태 구분.

## P22-S06 목표와 측정 구분

결과 해석과 제출물 확인

- 목표 — 640×480, 10 FPS 이상

- 파일 — 가상 점수

- Windows — NOT_RUN

E22 실행 환경과 상태를 기록한다. FPS 실측값 없음.

## 실행 경로와 대체 운영

[CPU Colab](../../p07_lab/cpu_workshop_colab.ipynb)에서 Run all. 로컬 대체: 저장소 루트에서 `python docs/2027_vision_ai_24h/p07_lab/cpu_workshop.py`. 필요한 Pillow 환경은 기존 가이드 참고. GPU 미배정/실행 불가 시 기존 증거를 분석하고 신규 실행 NOT_RUN으로 기록.

## 제출과 검증

E22: 팀/개인 ID, 입력·예측·관측/미실행, 근거/해석, AI 사용 및 검증, 상태(PASS/FAIL/NOT_RUN/HOLD). 기본 완료 후 심화 선택, 미수행 감점 없음. 기존 실제 제조 학습·독립 평가 NOT_RUN, 원본/권리/그룹 HOLD, 공식 평가 HOLD, Windows 제외 NOT_RUN.

## 출처

- [P08_DAY3_LECTURE_KO.md](../../P08_DAY3_LECTURE_KO.md)

- [P04_SESSION_PLAN_KO.md](../../P04_SESSION_PLAN_KO.md)

- [P07_STUDENT_LAB_GUIDE_KO.md](../../P07_STUDENT_LAB_GUIDE_KO.md)

- [p07_lab/cpu_workshop.py](../../p07_lab/cpu_workshop.py)

- [p07_lab/cpu_workshop_colab.ipynb](../../p07_lab/cpu_workshop_colab.ipynb)

- [p05_lab/core.py](../../p05_lab/core.py)

- [p05_lab/windows_webcam.py](../../p05_lab/windows_webcam.py)
