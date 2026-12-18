import requests
from bs4 import BeautifulSoup

def extract_image_info(url):
    print(f"[{url}] 웹페이지 분석을 시작합니다...\n")
    
    # 1. 쇼핑몰 URL에 접속하여 HTML 데이터를 가져옵니다.
    response = requests.get(url)
    
    # 2. BeautifulSoup을 사용해 HTML 문서를 파싱합니다.
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # 3. 문서 내의 모든 img 태그를 찾습니다.
    img_tags = soup.find_all('img')
    print(f"총 {len(img_tags)}개의 이미지를 찾았습니다.\n")
    
    # 4. 각 img 태그에서 src와 alt 속성을 추출합니다.
    for i, img in enumerate(img_tags, 1):
        src = img.get('src')
        # alt 값이 없으면 기획안에 따라 'NO_ALT_TEXT'를 기본값으로 사용합니다.
        alt = img.get('alt', 'NO_ALT_TEXT') 
        
        print(f"[이미지 {i}]")
        print(f"- 경로(src): {src}")
        print(f"- 기존 대체 텍스트(alt): {alt}\n")

# 테스트용 URL (실제 쇼핑몰 주소나 테스트하고 싶은 웹페이지 주소로 변경 가능합니다)
test_url = "https://example.com" 
extract_image_info(test_url)