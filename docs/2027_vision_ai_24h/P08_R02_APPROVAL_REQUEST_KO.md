# P08-R02 권리/그룹 승인 요청 및 회신 양식 (미발송)
## A. VisA 저자/데이터 관리 담당자 문의 초안
Subject: VisA candle subset – physical specimen and capture-session grouping for independent evaluation

Dear VisA dataset team,

We are preparing an educational vision inspection exercise using the official VisA_20220922.tar and the 2cls_highshot split. The candle annotation contains image, label and mask, and the split CSV contains object, split, label, image and mask. Could you clarify whether the official train/test split is independent at the physical candle specimen, package, production batch, or capture-session level? If available, could you provide a mapping of image paths to these group identifiers, or documented guidance for constructing a group-disjoint validation split inside the official train set? No personal information is needed.

Thank you.
## B. TorchVision maintainer 문의 초안
Subject: Permission and redistribution scope for official MobileNetV3-Small IMAGENET1K_V1 pretrained weights

Could you identify authoritative terms for the exact official artifact mobilenet_v3_small-047dcff4.pth (SHA-256 047dcff4addef86ea5bc2eff13c9614dc11f47ab1160d0a71a25e7db994f4e1f)? We plan to use the weights for private noncommercial educational/research validation and possibly an institutional paid training class, fine-tune on a CC BY 4.0 industrial dataset, and want to distinguish use in training from redistribution of original and derived weights (including private instructor repository). Please clarify the applicable terms for each use and any attribution or redistribution limitations.
## C. 사용자/기관 승인 항목
- 데이터 기관 반입 및 승인된 무료 Colab 사용: 근거/회신 참조, 범위, 날짜.
- 물리 그룹 매핑 또는 공식 독립성 근거: source URI/버전/hash, 의미와 범위.
- weight 정확한 SHA 사용권 및 파생물 이관/공개권 각각: 근거/조건. 공개 금지일 경우 훈련 승인과 배포 승인 별개.
- 기준 변경 필요 시 선택: 공식 이미지 단위 benchmark(물리 독립성 주장 금지), 또는 weights=None 별도 실험(전이학습 M0/M1 대체로 간주 금지), 또는 다른 데이터/weight 후보 재검토. 승인 전 기존 게이트 유지.
문의 발송 및 외부 회신 NOT_RUN. 확인되지 않은 권리를 승인한다고 기록하지 않는다.
