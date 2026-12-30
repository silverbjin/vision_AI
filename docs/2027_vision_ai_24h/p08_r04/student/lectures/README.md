# R04-G 강의록 개선 후보
R03 145장 통합 및 49장 일차별 그대로 보존. 96개 제안 delta는 qa/slide_delta.json에 저장. A 장별 정량 점수 및 C 브라우저, F 실제 모델 검수 등이 미완료되어 최종 장표 저작/재렌더/원본 크기 검수는 NOT_RUN. PPTX를 새로 만들었다고 주장하지 않는다.

## R04-R01 후속 개선본 (조건부 검토 후보)
위 단락은 이전 시점 이력. R04-R01에서 실제 PPTX 제작 및 292장 렌더 완료; 전체 원본 크기 및 수업 검증 미완료.
- [통합 145장](P08_R04_24_PERIODS_KO.pptx)
- [DAY 1 49장](P08_R04_DAY1_KO.pptx) · [DAY 2 49장](P08_R04_DAY2_KO.pptx) · [DAY 3 49장](P08_R04_DAY3_KO.pptx)
- [장표 매핑](slide_manifest.json) · [시각 원장](visual_ledger.json) · [콘텐츠 변경](../../qa/r01/slide_delta_applied.json) · [검수](../../qa/r01/pptx_verification.json)
- 자체 editable text/shapes만, R03 template 고정. [빌더](build_r01.mjs)와 [입력](lecture_content_r01.json). 재현용 환경: Node 및 기존 R03과 동일한 @oai/artifact-tool 런타임, Noto Sans CJK KR. 예: `node build_r01.mjs ./output`. 해당 런타임이 없는 일반 학생 PC에서는 배포 PPTX를 사용한다. 재현 결과의 파일 SHA(메타데이터 포함)는 실행별 달라질 수 있음.
- 제조 권리·공식 평가 HOLD, 제조 실측 및 Windows NOT_RUN, 기존 합성 유효성 FAIL 유지.
