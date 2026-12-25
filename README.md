**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# fruitfly-lab-expressions-for-image-prompt

그림 한 장을 열 가지 항목(포즈 · 카메라 위치 · 구도 · 주변 배경 · 헤어스타일 · 의상과 분위기 · 신체 비율 · 피부색 비율 · 감정 · 화풍)으로 나눠 읽고, 연구실 캐릭터 네 명(하루·시아·모아·작화선생)의 구조화된 프롬프트로 조립하는 연습장입니다. 작업 저장소: `drawing_lab_prompt_design_00`.

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.vi.html) |
<!-- /i18n:langtable -->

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

## 구조 분해 페이지 (2026-12-20)
- `prompts/src_NNN.html` 508장 — 원본마다 열 가지(포즈·카메라 위치·구도·배경·헤어·의상과 분위기·신체 비율·피부색 비율·감정·화풍)와 실제로 돌린 구조화된 프롬프트, 로컬 생성 결과(Qwen-Image-2.1)를 함께 보입니다.
- 만들기: `python3 tools/make_pages.py <drawing_lab_prompt_design_00 폴더> <원본 그림 폴더들>` — 원본 그림은 싣지 않고, 피부색 비율은 원본에서 계산한 숫자만 남깁니다.
- 실존 인물·광고·방송 캡처·팬아트로 보이는 원본은 페이지를 만들지 않습니다.

---

<a id="en"></a>

# fruitfly-lab-expressions-for-image-prompt

A practice board that reads a picture in ten categories (pose · camera position · composition · background · hairstyle · outfit and mood · body proportions · skin-tone ratio · emotion · style) and assembles it into structured prompts for four lab characters (Haru, Sia, Moa, Sketch Teacher). Working repository: `drawing_lab_prompt_design_00`.

## Language

This series is available in the Korean original and six translations.

- How to choose: use the 🌐 language selector in the top menu bar, or the 🌐 banner at the bottom right. The chosen language is remembered by the browser.
- Auto-switch: on the first visit to the Korean page, if the browser language is supported, it moves to that language version. Opening a translated address stays on that version.
- Append `?lang=en` (or similar) to the address to open that language directly.
- Language files follow the pattern `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | View |
|---|---|---|
| 한국어 | `index.html` | [View](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.html) |
| English | `index.en.html` | [View](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.en.html) |
| 中文 | `index.zh.html` | [View](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.zh.html) |
| 日本語 | `index.ja.html` | [View](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.uz.html) |
| Русский | `index.ru.html` | [View](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.vi.html) |
<!-- /i18n:langtable -->

## Common exposure baseline is admin only
- On the page, prompts show only the markers `{{BASELINE}}` at the baseline spot and `{{LOW_ANGLE}}` at the low-angle exposure sentence spot.
- The baseline original text is kept only as the **encrypted** file `admin/baseline.enc.json`. The plaintext is not uploaded to the repository (`.gitignore`).
- The admin enters the passphrase under 'Admin view' at the bottom of the page; it is decrypted in the browser, and copying also includes the baseline (PBKDF2-SHA256 250,000 iterations → AES-256-GCM; used only in this tab and never stored).

### Making the encrypted file (on your own computer, once)
```bat
pip install cryptography
python tools\encrypt_baseline.py admin\baseline_plain.json
```
Enter the passphrase on screen when running (12+ characters). Commit only the generated `admin\baseline.enc.json`. To change the baseline, edit the plaintext and run the same command again.

Written by Ahn Sangsun (CEO, M-Robo Inc.)

## Structure breakdown page (2026-12-20)
- `prompts/src_NNN.html` — 508 pictures. For each source it shows ten categories (pose, camera position, composition, background, hair, outfit and mood, body proportions, skin-tone ratio, emotion, style), the structured prompt actually run, and the local generation result (Qwen-Image-2.1).
- 만들기: `python3 tools/make_pages.py <drawing_lab_prompt_design_00 폴더> <원본 그림 폴더들>` — 원본 그림은 싣지 않고, 피부색 비율은 원본에서 계산한 숫자만 남깁니다.
- Sources that look like real people, ads, broadcast captures, or fan art do not get a page.

---

<a id="zh"></a>

# fruitfly-lab-expressions-for-image-prompt

把一张图按十个角度（姿势·镜头位置·构图·周边背景·发型·服装与氛围·身体比例·肤色比例·情绪·画风）拆开阅读，并用实验室四位角色（小晴·西娅·茉雅·作画老师）的结构化提示词进行拼装练习的工作台。工作仓库：`drawing_lab_prompt_design_00`。

## 语言

本系列可以用韩语原版及六种外语版阅读。

- 选择方法：点击页面顶部菜单中的 🌐 语言选择框，或右下角的 🌐 横幅即可选择。所选语言会记录在浏览器中。
- 自动切换：首次进入韩语页面时，如果浏览器语言是受支持的语言，会自动切换到该语言版本。以译文版地址进入时则直接打开。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.vi.html) |
<!-- /i18n:langtable -->

## 通用尺度基准线仅限管理员查看
- 页面提示词中，基准线位置只显示占位符 `{{BASELINE}}`，低角度尺度句位置只显示 `{{LOW_ANGLE}}`。
- 基准线原文只以**加密文件** `admin/baseline.enc.json` 保存，明文不上传到仓库（`.gitignore`）。
- 管理员可在页面底部的「管理员查看」中输入口令，在浏览器内解密查看；复制时基准线也会一并包含（PBKDF2-SHA256 250,000 次 → AES-256-GCM，仅在本标签页使用，不做保存）。

### 生成加密文件（在您的电脑上执行一次）
```bat
pip install cryptography
python tools\encrypt_baseline.py admin\baseline_plain.json
```
口令在运行时于屏幕上输入（至少 12 个字符）。只提交生成的 `admin\baseline.enc.json`。修改基准线时，先改明文，再重新执行同一命令。

作者 · 安相善（M-Robo 公司 CEO）

## 结构拆解页面（2026-12-20）
- `prompts/src_NNN.html` 共 508 张——每张原图都包含十个角度（姿势·镜头位置·构图·背景·发型·服装与氛围·身体比例·肤色比例·情绪·画风），并展示实际使用的结构化提示词与本地生成结果（Qwen-Image-2.1）。
- 만들기: `python3 tools/make_pages.py <drawing_lab_prompt_design_00 폴더> <원본 그림 폴더들>` — 원본 그림은 싣지 않고, 피부색 비율은 원본에서 계산한 숫자만 남깁니다.
- 疑似真实人物、广告、播出截图或同人作品的原图，不生成页面。

---

<a id="ja"></a>

# fruitfly-lab-expressions-for-image-prompt

一枚の絵を十の観点（ポーズ・カメラ位置・構図・周辺の背景・髪型・衣装と雰囲気・身体の比率・肌色の割合・感情・画風）で読み、研究室のキャラクター四人（ハル・シア・モア・作画先生）の構造化プロンプトで組み立てる練習場です。作業リポジトリ: `drawing_lab_prompt_design_00`。

## 言語

このシリーズは韓国語の原本と外国語版6種類で見られます。

- 選び方: 画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語のページに初めて入ったとき、ブラウザの言語が対応言語であればその言語版に移ります。翻訳版のアドレスで開いた場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.vi.html) |
<!-- /i18n:langtable -->

## 共通の露出度の基準線は管理者のみ
- ページのプロンプトには、基準線の位置に `{{BASELINE}}`、低いアングルの露出度の文の位置に `{{LOW_ANGLE}}` という表示だけがあります。
- 基準線の原文は **暗号文** `admin/baseline.enc.json` としてのみ置きます。平文はリポジトリにあげません（`.gitignore`）。
- 管理者は、ページ下部の「管理者表示」に合言葉を入れると、ブラウザ内で復号されて見え、コピーするとき基準線も一緒に入ります（PBKDF2-SHA256 250,000回 → AES-256-GCM。このタブでだけ使い、保存しません）。

### 暗号文の作り方（ご自身のパソコンで一度だけ）
```bat
pip install cryptography
python tools\encrypt_baseline.py admin\baseline_plain.json
```
合言葉は実行時に画面で入力します（12文字以上）。できあがった `admin\baseline.enc.json` だけをコミットします。基準線を直すときは平文を直してから、同じコマンドをもう一度実行します。

文 · 安相善（(株)M-Robo 代表）

## 構造分解ページ（2026-12-20）
- `prompts/src_NNN.html` 508枚 — 原本ごとに十の観点（ポーズ・カメラ位置・構図・背景・髪型・衣装と雰囲気・身体の比率・肌色の割合・感情・画風）と、実際に回した構造化プロンプト、ローカル生成の結果（Qwen-Image-2.1）をあわせて示します。
- 만들기: `python3 tools/make_pages.py <drawing_lab_prompt_design_00 폴더> <원본 그림 폴더들>` — 원본 그림은 싣지 않고, 피부색 비율은 원본에서 계산한 숫자만 남깁니다.
- 実在の人物・広告・放送のキャプチャ・ファンアートに見える原本はページを作りません。

---

<a id="uz"></a>

# fruitfly-lab-expressions-for-image-prompt

Bu sahifa rasmni o‘nta jihat (poza · kamera joylashuvi · kompozitsiya · atrofdagi fon · soch uslubi · kiyim va kayfiyat · tana nisbati · teri rangi nisbati · his · uslub) bo‘yicha o‘qiydi va laboratoriya qahramonlari to‘rt kishi (Haru · Sia · Moa · Rassom ustoz) tuzilmali prompt bilan qanday yig‘ilishini ko‘rsatadi. Ish omborida: `drawing_lab_prompt_design_00`.

## Til

Bu seriya koreys tilidagi asl nusxa va 6 ta chet tilidagi nusxada ko‘rish mumkin.

- Tanlash usuli: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxati yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreys tilidagi sahifaga birinchi marta kirganda, brauzer tili qo‘llab-quvvatlanadigan til bo‘lsa, o‘sha tildagi nusxaga o‘tadi. Tarjima nusxasi manzili bilan kirilsa, o‘sha holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda to‘g‘ridan-to‘g‘ri ochiladi.
- Til fayllari `nom.til_kodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.vi.html) |
<!-- /i18n:langtable -->

## Umumiy ochiqlik chegarasi faqat administratorga
- Sahifadagi promptlarda chegara o‘rnida `{{BASELINE}}`, past burchak ochiqlik jumlasi o‘rnida `{{LOW_ANGLE}}` belgisi bor, xolos.
- Chegaraning asl matni faqat **shifrlangan fayl** `admin/baseline.enc.json` sifatida saqlanadi. Ochiq matn omborga yuklanmaydi (`.gitignore`).
- Administrator sahifa pastidagi 'Administrator ko‘rinishi' bo‘limiga parol so‘zini kiritsa, brauzerda ochiladi va nusxa olinganda chegara ham birga qo‘shiladi (PBKDF2-SHA256 250 000 marta → AES-256-GCM, faqat shu yorliqda ishlatiladi, saqlanmaydi).

### Shifrlangan fayl yaratish (o‘z kompyuteringizda, bir marta)
```bat
pip install cryptography
python tools\encrypt_baseline.py admin\baseline_plain.json
```
Parol so‘zi buyruq ishga tushganda ekranda kiritiladi (kamida 12 belgi). Hosil bo‘lgan `admin\baseline.enc.json` faylini yuklang, xolos. Chegarani o‘zgartirsangiz, avval ochiq matnni tahrirlang, so‘ng buyruqni yana bajaring.

Muallif · Ahn Sangsun (M-Robo kompaniyasi rahbari)

## Tuzilishni tahlil qilish sahifasi (2026-12-20)
- `prompts/src_NNN.html` 508 ta — har bir asl rasm uchun o‘n jihat (poza · kamera joylashuvi · kompozitsiya · fon · soch · kiyim va kayfiyat · tana nisbati · teri rangi nisbati · his · uslub) hamda haqiqatda ishlatilgan tuzilmali prompt va mahalliy yaratish natijasi (Qwen-Image-2.1) birga ko‘rsatiladi.
- 만들기: `python3 tools/make_pages.py <drawing_lab_prompt_design_00 폴더> <원본 그림 폴더들>` — 원본 그림은 싣지 않고, 피부색 비율은 원본에서 계산한 숫자만 남깁니다.
- Haqiqiy shaxslar, reklama, efir kadrlari yoki fanart ko‘rinishidagi asl rasmlar uchun sahifa yaratilmaydi.

---

<a id="ru"></a>

# fruitfly-lab-expressions-for-image-prompt

Практикум по разбору картинки на десять частей (поза · положение камеры · композиция · фон · причёска · одежда и настроение · пропорции тела · соотношение оттенков кожи · эмоция · стиль). Из структурированных промптов четырёх персонажей лаборатории (Хару, Сия, Моа, Художник-постановщик) собирается новая картинка. Рабочий репозиторий: `drawing_lab_prompt_design_00`.

## Язык

Этот цикл доступен на корейском оригинале и на шести переводах.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, страница переходит на версию этого языка. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы открыть сразу на нужном языке, добавьте к адресу `?lang=en` (или другой код языка).
- Файлы переводов называются `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.vi.html) |
<!-- /i18n:langtable -->

## Общая базовая линия степени откровенности — только для администратора
- В промптах страницы на месте базовой линии стоит только метка `{{BASELINE}}`, на месте формулировки низкого ракурса — `{{LOW_ANGLE}}`.
- Исходный текст базовой линии хранится только в **зашифрованном** виде, в файле `admin/baseline.enc.json`. Открытый текст в репозиторий не загружается (`.gitignore`).
- Администратор может вставить парольную фразу в «Посмотреть как администратор» внизу страницы — текст раскроется в браузере, а при копировании вместе с ним попадут и контрольные линии (PBKDF2-SHA256 250 000 итераций → AES-256-GCM, только в этой вкладке, не сохраняется).

### Как создать зашифрованный файл (на вашем компьютере, один раз)
```bat
pip install cryptography
python tools\encrypt_baseline.py admin\baseline_plain.json
```
Пароль вводится на экране при запуске (не менее 12 символов). В репозиторий коммитится только созданный `admin\baseline.enc.json`. Чтобы изменить базовую линию, поправьте открытый текст и снова выполните ту же команду.

Автор · Ан Сансун (генеральный директор M-Robo)

## Страница разбора структуры (2026-12-20)
- `prompts/src_NNN.html` — 508 картинок. Для каждого исходника показаны десять частей (поза, положение камеры, композиция, фон, причёска, одежда и настроение, пропорции тела, соотношение оттенков кожи, эмоция, стиль), реально использованный структурированный промпт и результат локальной генерации (Qwen-Image-2.1).
- 만들기: `python3 tools/make_pages.py <drawing_lab_prompt_design_00 폴더> <원본 그림 폴더들>` — 원본 그림은 싣지 않고, 피부색 비율은 원본에서 계산한 숫자만 남깁니다.
- Исходники, похожие на изображения реальных людей, рекламу, кадры из эфира или фанатское творчество, страниц не получают.

---

<a id="vi"></a>

# fruitfly-lab-expressions-for-image-prompt

Xưởng thực hành đọc một bức tranh theo mười mục (dáng · vị trí camera · bố cục · nền · kiểu tóc · trang phục và không khí · tỷ lệ cơ thể · tỷ lệ màu da · cảm xúc · họa phong) và lắp ghép thành prompt có cấu trúc cho bốn nhân vật phòng thí nghiệm (Haru · Sia · Moa · Tác họa tiên sinh). Kho làm việc: `drawing_lab_prompt_design_00`.

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là một ngôn ngữ được hỗ trợ thì chuyển sang bản dịch tương ứng. Nếu đã vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ (ví dụ như vậy) để mở thẳng bằng ngôn ngữ đó.
- Tên file bản dịch có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/index.vi.html) |
<!-- /i18n:langtable -->

## Mốc tiêu chuẩn chung chỉ dành cho quản trị viên
- Trong prompt của trang chỉ có ký hiệu `{{BASELINE}}` ở chỗ mốc tiêu chuẩn và `{{LOW_ANGLE}}` ở chỗ câu về góc thấp.
- Nội dung gốc của mốc tiêu chuẩn chỉ được lưu dưới dạng **bản mã hóa** `admin/baseline.enc.json`. Bản rõ không được đưa lên kho lưu trữ (`.gitignore`).
- Quản trị viên nhập cụm mật khẩu vào "Xem cho quản trị viên" ở cuối trang để giải mã ngay trong trình duyệt; khi sao chép, mốc tiêu chuẩn cũng được đưa vào (PBKDF2-SHA256 250.000 vòng → AES-256-GCM, chỉ dùng trong tab này và không lưu).

### Tạo bản mã hóa (trên máy của bạn, một lần)
```bat
pip install cryptography
python tools\encrypt_baseline.py admin\baseline_plain.json
```
Cụm mật khẩu được nhập trên màn hình khi chạy (từ 12 ký tự trở lên). Chỉ commit `admin\baseline.enc.json` được tạo ra. Khi sửa mốc tiêu chuẩn, sửa bản rõ rồi chạy lại cùng lệnh.

Viết bởi Ahn Sangsun (Giám đốc điều hành M-Robo)

## Trang phân tích cấu trúc (2026-12-20)
- `prompts/src_NNN.html` — 508 trang, mỗi ảnh gốc hiển thị mười mục (dáng · vị trí camera · bố cục · nền · kiểu tóc · trang phục và không khí · tỷ lệ cơ thể · tỷ lệ màu da · cảm xúc · họa phong), cùng prompt có cấu trúc đã chạy thật và kết quả tạo cục bộ (Qwen-Image-2.1).
- 만들기: `python3 tools/make_pages.py <drawing_lab_prompt_design_00 폴더> <원본 그림 폴더들>` — 원본 그림은 싣지 않고, 피부색 비율은 원본에서 계산한 숫자만 남깁니다.
- Ảnh gốc trông giống người thật, quảng cáo, ảnh chụp chương trình phát sóng hoặc fan art thì không tạo trang.
