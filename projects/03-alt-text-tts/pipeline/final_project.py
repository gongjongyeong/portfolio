import cv2
import numpy as np
import requests
import pytesseract
from bs4 import BeautifulSoup
from io import BytesIO
from PIL import Image

# ⚠️ Tesseract 설치 경로를 본인 PC 환경에 맞게 확인해 주세요.
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def process_image_and_get_text(image_url):
    """
    [2단계 & 3단계 통합] 이미지를 다운로드, 전처리(가우시안 블러)한 뒤 텍스트를 추출합니다.
    """
    try:
        # 💡 핵심 수정 부분: 크롬 브라우저인 척 위장하는 신분증(User-Agent) 생성
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        # 1. 이미지 다운로드 (위조한 신분증을 함께 보냅니다)
        response = requests.get(image_url, headers=headers, verify=False)
        
        # 서버가 정상적으로 응답(200 OK)했는지 확인
        if response.status_code != 200:
            return f"서버 접근 거부 (상태 코드: {response.status_code})"

        img_pil = Image.open(BytesIO(response.content))
        
        # 2. OpenCV 형식으로 변환
        img_cv = np.array(img_pil)
        if len(img_cv.shape) == 3 and img_cv.shape[2] == 3:
            img_cv = cv2.cvtColor(img_cv, cv2.COLOR_RGB2BGR)

        # 3. 가우시안 블러 전처리 (노이즈 제거)
        blurred_img = cv2.GaussianBlur(img_cv, (5, 5), 0)
        
        # 4. Pytesseract로 텍스트 추출 (영어+한글)
        extracted_text = pytesseract.image_to_string(blurred_img, lang='eng+kor').strip()
        
        return extracted_text if extracted_text else "의미 있는 텍스트를 찾지 못했습니다."
        
    except Exception as e:
        print(f"이미지 처리 중 오류 발생 ({image_url}): {e}")
        return "이미지 로드 실패"

def auto_generate_alt_tags(html_content):
    """
    [1단계 & 4단계 통합] HTML 문서를 파싱하고, 각 이미지의 alt 속성을 AI 분석 결과로 업데이트합니다.
    """
    # 💡 타이틀 변경: 공종영의 프로젝트!
    print("=== 🚀 공종영의 프로젝트: 이미지 대체텍스트 자동 생성 시작 ===\n")
    
    # 1. BeautifulSoup을 사용해 HTML 문서 파싱
    soup = BeautifulSoup(html_content, 'html.parser')
    img_tags = soup.find_all('img')
    
    print(f"총 {len(img_tags)}개의 이미지를 발견했습니다. 변환을 시작합니다...\n")
    
    # 2. 모든 img 태그를 순회하며 작업 수행
    for i, img in enumerate(img_tags, 1):
        src = img.get('src')
        old_alt = img.get('alt', '없음')
        
        print(f"[{i}번 이미지 작업 중...] 경로: {src}")
        
        if src:
            # 3. AI 이미지 분석 및 텍스트 추출 함수 호출
            new_text = process_image_and_get_text(src)
            
            # 4. 추출된 텍스트로 alt 속성 덮어쓰기
            img['alt'] = new_text
            
            print(f"   - 기존 alt: {old_alt}")
            print(f"   - 🎯 신규 alt: {img['alt']}\n")
        else:
            print("   - src 경로가 없어 건너뜁니다.\n")
            
    # 5. 수정이 완료된 최종 HTML 반환
    return str(soup)

# --------------------------------------------------------
# 🧪 통합 테스트 실행
# --------------------------------------------------------

sample_html = """
<!DOCTYPE html>
<html lang="ko">
<head><title>공종영의 프로젝트 쇼핑몰</title></head>
<body>
    <h1>여름 신상 상세페이지</h1>
    <img src="https://www.google.com/images/branding/googlelogo/1x/googlelogo_color_272x92dp.png">
</body>
</html>
"""
final_html_result = auto_generate_alt_tags(sample_html)

print("=== ✨ 모든 작업이 완료되었습니다. 최종 HTML 코드 ✨ ===")
print(final_html_result)