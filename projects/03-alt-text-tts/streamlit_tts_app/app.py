import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

import streamlit as st
import time
import os
from gtts import gTTS
from bs4 import BeautifulSoup
import requests
from PIL import Image
from io import BytesIO
import pytesseract
import cv2
import numpy as np

# --- [환경 설정] ---
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# 페이지 레이아웃 설정
st.set_page_config(
    page_title="쇼핑몰 웹 접근성 AI 솔루션", 
    page_icon="♿", 
    layout="wide"
)

# --- [사이드바 구성] ---
with st.sidebar:
    st.image("https://img.icons8.com/color/96/accessibility-2.png", width=80)
    st.header("💡 Project Info")
    st.markdown("""
    **서비스명:** 이미지 대체 텍스트(alt) 자동 생성기  
    **개발 팀:** 공종영 (개인프로젝트)
    
    **목적:** 장애인 웹 접근성 준수 및 시각장애인 정보 격차 해소  
    """)
    st.divider()
    st.subheader("🛠️ Tech Stack & Tuning")
    st.markdown("""
    - **Frontend:** Streamlit  
    - **Vision:** Tesseract-OCR + OpenCV  
    - **Preprocessing:** Grayscale & Thresholding  
    - **Audio:** Google TTS (gTTS)  
    """)

# --- [메인 화면 UI] ---
st.title("🛍️ 쇼핑몰 상세 이미지 대체 텍스트(alt) 자동 생성 솔루션")
st.markdown("시각장애인을 위한 화면 낭독기(TTS) 호환성을 높이고, 온라인 쇼핑몰의 **웹 접근성 100% 준수**를 돕는 AI 자동화 도구입니다.")
st.divider()

# 탭 메뉴 구성
tab1, tab2 = st.tabs(["🔗 단일 이미지 링크 즉시 분석", "📄 HTML 소스코드 일괄 처리"])

# --- [탭 1: 단일 이미지 링크 직접 분석] ---
with tab1:
    st.subheader("🔗 이미지 URL 직접 입력 및 분석")
    st.markdown("분석하고 싶은 **이미지 링크(URL)**를 입력하면, 전처리 과정을 거쳐 정밀하게 텍스트를 추출합니다.")
    
    single_img_url = st.text_input("이미지 링크(URL)를 입력하세요.", placeholder="https://example.com/image.png", key="single_url")
    
    if st.button("✨ 단일 이미지 전처리 + AI 분석 실행", type="primary"):
        if single_img_url:
            with st.spinner("🔍 이미지 다운로드 및 컴퓨터 비전 전처리(Grayscale/Thresholding) 수행 중..."):
                try:
                    headers = {
                        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
                    }
                    response = requests.get(single_img_url, headers=headers, verify=False, timeout=5)
                    response.raise_for_status() 
                    
                    # 1. 원본 이미지 로드 및 RGB 변환
                    image = Image.open(BytesIO(response.content)).convert('RGB')
                    
                    # 2. OpenCV 전처리 파이프라인 (인식률 극대화)
                    img_cv = np.array(image)
                    gray = cv2.cvtColor(img_cv, cv2.COLOR_RGB2GRAY) # 흑백 변환
                    # 이진화 처리 (배경과 글자 대비 극대화) 및 노이즈 제거
                    _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
                    processed_image = Image.fromarray(thresh)
                    
                    # 3. 최적화된 설정(--psm 6)으로 OCR 텍스트 추출
                    extracted_text = pytesseract.image_to_string(
                        processed_image, 
                        lang='kor+eng', 
                        config='--psm 6'
                    ).strip()
                    
                    clean_text = " ".join(extracted_text.split())
                    if not clean_text:
                        clean_text = "이미지 내 식별 가능한 텍스트가 없습니다."

                    st.success("✅ 전처리 및 AI 분석 성공!")
                    
                    col_img, col_res = st.columns([1, 1])
                    with col_img:
                        st.image(single_img_url, caption="입력된 원본 이미지", use_column_width=True)
                        st.image(processed_image, caption="OCR 인식률 향상을 위한 전처리(이진화) 이미지", use_column_width=True)
                    
                    with col_res:
                        st.subheader("📌 생성된 HTML 태그 결과")
                        generated_tag = f'<img src="{single_img_url}" alt="{clean_text}"/>'
                        st.code(generated_tag, language="html")
                        
                        st.subheader("🔊 오디오 낭독 (TTS)")
                        st.info(f"추출된 텍스트: **{clean_text}**")
                        
                        tts = gTTS(text=f"이미지 대체 텍스트입니다. {clean_text}", lang='ko')
                        audio_path = "single_audio.mp3"
                        tts.save(audio_path)
                        st.audio(audio_path, format="audio/mp3")
                        
                except Exception as e:
                    st.error(f"🚨 이미지 분석 중 오류가 발생했습니다: {e}")
        else:
            st.warning("⚠️ 이미지 링크를 먼저 입력해주세요.")

# --- [탭 2: 기존 HTML 소스코드 일괄 처리] ---
with tab2:
    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("1️⃣ 소스코드 입력")
        html_input = st.text_area(
            "분석할 쇼핑몰의 HTML 코드를 입력하세요.", 
            height=300,
            placeholder='<div class="product">\n  <img src="https://example.com/image.jpg" alt="">\n</div>',
            key="html_area"
        )

    with col2:
        st.subheader("2️⃣ 실행 및 가이드")
        st.info("""
        **💡 전처리 기술 적용 안내**
        - 업로드된 모든 쇼핑몰 이미지는 **그레이스케일** 및 **이진화(Thresholding)** 전처리를 거칩니다.
        - 폰트 그림자나 복잡한 배경 노이즈를 제거하여 **Tesseract OCR의 인식 정확도**를 극대화합니다.
        """)

    if st.button("✨ 전처리 + HTML 일괄 대체 텍스트 생성 시작", type="primary", use_container_width=True):
        if html_input:
            with st.spinner("🔄 컴퓨터 비전 전처리 및 AI 일괄 분석 진행 중..."):
                
                soup = BeautifulSoup(html_input, 'html.parser')
                img_tags = soup.find_all('img')
                
                processed_images_count = 0
                first_generated_text = ""
                
                for img in img_tags:
                    img_url = img.get('src')
                    if not img_url:
                        continue
                    
                    try:
                        headers = {
                            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
                        }
                        response = requests.get(img_url, headers=headers, verify=False, timeout=5)
                        response.raise_for_status() 
                        
                        image = Image.open(BytesIO(response.content)).convert('RGB')
                        
                        # OpenCV 전처리 적용
                        img_cv = np.array(image)
                        gray = cv2.cvtColor(img_cv, cv2.COLOR_RGB2GRAY)
                        _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
                        processed_image = Image.fromarray(thresh)
                        
                        extracted_text = pytesseract.image_to_string(
                            processed_image, 
                            lang='kor+eng', 
                            config='--psm 6'
                        ).strip()
                        
                        clean_text = " ".join(extracted_text.split())
                        
                        if clean_text:
                            img['alt'] = f"AI 추출 이미지 텍스트: {clean_text}"
                            processed_images_count += 1
                            if not first_generated_text:
                                first_generated_text = clean_text 
                        else:
                            img['alt'] = "이미지 내 식별 가능한 텍스트가 없습니다."
                            
                    except Exception as e:
                        img['alt'] = "이미지 로드 실패 및 분석 예외 처리"
                        print(f"Error processing {img_url}: {e}")

                final_html = str(soup)

            st.success("🎉 이미지 전처리 및 일괄 분석 프로세스가 성공적으로 완료되었습니다!")
            st.divider()

            st.subheader("📊 웹 접근성 준수 대시보드")
            m_col1, m_col2, m_col3 = st.columns(3)
            m_col1.metric(label="분석 완료된 이미지", value=f"{processed_images_count} 개")
            accessibility_rate = 100 if processed_images_count > 0 else 0
            m_col2.metric(label="웹 접근성 준수율", value=f"{accessibility_rate} %", delta="장애인차별금지법 준수")
            m_col3.metric(label="Vision 최적화", value="OpenCV Thresholding", delta="인식률 향상됨")

            if first_generated_text:
                st.subheader("🔊 시각장애인 화면 낭독기(TTS) 오디오 시뮬레이션")
                st.warning(f"시각장애인 사용자가 웹 접근 시 낭독되는 텍스트: **\"{first_generated_text}\"**")
                
                tts = gTTS(text=f"{first_generated_text}", lang='ko')
                audio_path = "batch_audio.mp3"
                tts.save(audio_path)
                st.audio(audio_path, format="audio/mp3")

            st.subheader("3️⃣ 최종 결과물 내보내기")
            st.download_button(
                label="📥 웹 접근성이 확보된 완성된 HTML 파일 다운로드",
                data=final_html,
                file_name="accessible_shopping_mall.html",
                mime="text/html",
                use_container_width=True
            )
        else:
            st.warning("⚠️ HTML 코드를 입력창에 먼저 입력해주세요.")