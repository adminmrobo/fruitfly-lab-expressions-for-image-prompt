# fruitfly-lab-expressions-for-image-prompt

그림 한 장을 열 가지 항목(포즈 · 카메라 위치 · 구도 · 주변 배경 · 헤어스타일 · 의상과 분위기 · 신체 비율 · 피부색 비율 · 감정 · 화풍)으로 나눠 읽고, 연구실 캐릭터 네 명(하루·시아·모아·작화선생)의 구조화된 프롬프트로 조립하는 연습장입니다. 작업 저장소: `drawing_lab_prompt_design_00`.

## 공통 수위 기준선은 관리자만
- 페이지의 프롬프트에는 기준선 자리에 `{{BASELINE}}`, 로우 앵글 수위 문장 자리에 `{{LOW_ANGLE}}` 표시만 있습니다.
- 기준선 원문은 **암호문** `admin/baseline.enc.json`으로만 둡니다. 평문은 저장소에 올리지 않습니다(`.gitignore`).
- 관리자는 페이지 아래 '관리자 보기'에 암호 문구를 넣으면 브라우저 안에서 풀려 보이고, 복사할 때 기준선까지 함께 들어갑니다(PBKDF2-SHA256 250,000회 → AES-256-GCM, 이 탭에서만 쓰고 저장하지 않음).

### 암호문 만들기 (회원님 컴퓨터, 한 번)
```bat
pip install cryptography
python tools\encrypt_baseline.py admin\baseline_plain.json
```
암호 문구는 실행할 때 화면에서 입력합니다(12자 이상). 만들어진 `admin\baseline.enc.json`만 커밋합니다. 기준선을 고치면 평문을 고친 뒤 같은 명령을 다시 실행합니다.

글 · 안상선 ((주)M-Robo 대표)
