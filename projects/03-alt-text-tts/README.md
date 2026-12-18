# 03. 쇼핑몰 이미지 대체텍스트(alt) 자동 생성 + 음성 안내 서비스

> 🏆 2023 멋쟁이사자처럼 아이디어톤 **은상(2위)** · 4인 팀 → 이후 개인적으로 실제 파이프라인 구현

시각장애인은 화면낭독기로 웹을 이용하는데, 화면낭독기는 이미지의 `alt` 값을 읽습니다.
그런데 쇼핑몰 상세페이지 이미지는 대부분 `alt`가 비어 있거나 의미 없는 값이라 **상품 정보를 알 수 없습니다.**

이 서비스는
1. 이미지에서 텍스트를 읽어 **alt 값을 자동으로 만들고**,
2. 만든 설명을 **음성(TTS)으로 읽어줍니다.**

![architecture](architecture.png)

---

## 1. 파이프라인

| 단계 | 파일 | 내용 |
|---|---|---|
| 1. 수집 | `pipeline/step1_scraper.py` | BeautifulSoup으로 HTML의 `<img>` 주소와 기존 alt 추출 |
| 2. 전처리 | `pipeline/step2_preprocess.py` | OpenCV로 노이즈 제거(가우시안 블러)·이진화 → OCR 인식률 향상 |
| 3. 인식 | `pipeline/step3_ocr.py` | Tesseract OCR(`kor+eng`)로 이미지 속 글자 추출 |
| 4. 재작성 | `pipeline/step4_html_update.py` | 추출한 텍스트로 alt 속성을 채운 HTML 생성 |
| 통합 UI | `pipeline/app.py`, `final_project.py` | 1~4단계를 묶은 Streamlit 화면 |
| 음성 안내 | `streamlit_tts_app/app.py` | 생성한 alt 텍스트를 **gTTS로 한국어 음성 변환**해 재생 |

---

## 2. 트러블슈팅

| 문제 | 원인 | 해결 |
|---|---|---|
| `numpy.core.multiarray failed to import` | NumPy 2.0과 OpenCV 호환 문제 | `numpy<2`(1.26.4)로 고정 |
| 이미지 서버의 403/400 응답 | 기본 요청 헤더를 봇으로 판단 | 일반 브라우저 헤더로 요청, 실패 시 예외 처리로 서비스 유지 |
| 일부 이미지 로드 실패 시 전체 중단 | 예외 처리 없음 | `try-except`로 해당 이미지만 "로드 실패" 처리 |

> 테스트는 직접 만든 예시 페이지와 공개 이미지로 진행했습니다.

---

## 3. 한계와 다음 단계

- **글자가 없는 사진**(옷의 질감·핏 등)은 OCR로 설명할 수 없음 → 이미지 캡셔닝·멀티모달 모델 연동
- OCR 결과를 그대로 넣으면 문장이 어색할 수 있음 → 요약·정제 단계 추가
- 성능 지표(문자 정확도, 처리 시간) 측정 후 추가 예정

## 실행
```bash
pip install streamlit opencv-python pytesseract beautifulsoup4 requests pillow gTTS "numpy<2"
# Tesseract OCR 엔진과 한국어 데이터(kor) 설치 필요
streamlit run streamlit_tts_app/app.py
```

## 팀
한국교통대학교 코딩동아리 '뿌셔뿌셔팀' (4인) — 아이디어 기획·발표로 은상 수상.
코드 구현과 음성 안내 기능은 이후 개인적으로 고도화했습니다.
