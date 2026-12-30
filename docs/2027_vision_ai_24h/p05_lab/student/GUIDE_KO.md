# P05 학생 실습 가이드
## 시작: 현재 단계는 검증용 초안
2~3인 팀: 데이터 담당 / 모델 담당 / 검사·검증 담당. 역할을 교대한다. 실제 VisA와 전이학습 weight는 권리·원본·그룹 증거 승인 뒤에만 사용한다. 승인 전에는 합성 노트북을 실행한다. 이는 실제 제조 성능이 아니다.

1. Colab에서 아래 notebook을 열고 **런타임 > 런타임 유형 변경 > T4 GPU**를 선택한다. 무료 자원이 없으면 대기하거나 강사에게 알린다.
2. 합성 실습 셀의 seed, 224 입력, train 64 / val 16 / test 16을 확인한다. 이미지 생성 및 해시 검사 → S0/S1 학습 → val 임계값 결정 → 고정 test → 파일 판정 순이다. 제출: 실행 결과와 해석. 모든 결과를 제조 성능으로 일반화하지 않는다.
3. 승인된 실제 실습은 강사가 제공하는 로컬 경로에 원본, v0.csv, 선택 v1.csv, 공식 초기 state_dict를 준비한다. CSV 헤더: relative_path,label,group_id,split,sha256. OK/NG, train/val/test 표기를 준수한다. group_id 근거가 없으면 중단한다. 원본의 라이선스/출처/해시와 가중치 승인 참조는 별도 기록한다.
4. repository를 Colab에 clone한 후 p05_lab 폴더로 이동, 아래 예시를 실제 승인 경로로 바꿔 실행한다.
```bash
python train.py --root /content/approved_data --v0 /content/v0.csv --out /content/run_01 --weight /content/approved_initial.pth --rights-reference APPROVED_REFERENCE
```
M2는 승인 v1에 대해 `--v1 /content/v1.csv` 추가. M0/M1은 동일 초기화, LR만 변경. 기존 output 폴더 덮어쓰지 않는다.
5. frozen.json에서 선택 모델·threshold를 확인하고 evidence.json의 test 및 coverage를 해석한다. ERROR/REVIEW는 OK가 아니다. 미검률/오검률은 자동 판정된 사례 기준이며 coverage를 함께 본다.
6. 미니 사례: `python -m unittest -v test_core`의 bbox 테스트에서 Bolt·Nut 개수를 변경해 NG를 유도한다. BOLTS/YOLO 실학습 아님.
7. Windows 설계(실측 제외): 승인 checkpoint 복사 후 Python venv에 공식 PyTorch/torchvision CUDA 조합과 opencv-python, Pillow 설치. `python windows_webcam.py M1.pt --lo 0.45 --hi 0.55` (예시값을 실제 frozen threshold로 대체). q 종료. 카메라 미접속은 ERROR. 실제 검증은 이번 단계 범위 아님.
8. 팀 제출: 출처와 권리, manifest hash, 설정 차이, 학습 로그, 독립 test, 오검/미검/REVIEW/ERROR, 파일 처리시간, 개선 제안. 속도는 웹캠 FPS와 구별. E01~E24의 교시별 제출은 상위 P05_LAB_DESIGN_KO.md 참조.
