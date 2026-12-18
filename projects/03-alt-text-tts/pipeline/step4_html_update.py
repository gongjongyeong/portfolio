from bs4 import BeautifulSoup

def update_html_alt_tags(original_html, new_alt_text):
    print("=== 🛠️ HTML alt 속성 업데이트 시작 ===\n")
    
    # 1. BeautifulSoup을 사용하여 원본 HTML을 파싱(해석)합니다.
    soup = BeautifulSoup(original_html, 'html.parser')
    
    # 2. 문서 내의 모든 img 태그를 찾습니다.
    img_tags = soup.find_all('img')
    
    # 3. 찾은 img 태그들의 alt 속성을 3단계에서 추출한 새 텍스트로 덮어씌웁니다.
    for i, img in enumerate(img_tags, 1):
        old_alt = img.get('alt', '속성 없음')
        
        # 핵심 로직: alt 속성에 우리가 만든 새로운 텍스트를 강제로 주입합니다.
        img['alt'] = new_alt_text 
        
        print(f"[이미지 {i}] 업데이트 완료!")
        print(f"- 기존 alt: {old_alt}")
        print(f"- 변경된 alt: {img['alt']}\n")
        
    # 4. 수정이 완료된 BeautifulSoup 객체를 다시 HTML 문자열로 변환합니다.
    updated_html = str(soup)
    return updated_html

# --------------------------------------------------------
# 테스트 환경 세팅
# --------------------------------------------------------

# 가상의 쇼핑몰 원본 HTML 코드 (하나는 alt가 아예 없고, 하나는 의미 없는 alt가 있습니다)
sample_html = """
<html>
    <body>
        <h2>무신사 스탠다드 슬랙스 상세페이지</h2>
        
        <img src="https://example.com/pants_front.jpg">
        
        <img src="https://example.com/pants_detail.jpg" alt="상세설명이미지1">
        
    </body>
</html>
"""

# 3단계(OCR)에서 성공적으로 추출했다고 가정한 텍스트 
# (이전 단계에서 나온 'OpenCy lest'를 쓸 수도 있고, 상황 묘사를 가정할 수도 있습니다)
extracted_text = "슬랙스의 허리를 4~5cm까지 늘리는 것을 증명하는 이미지, 고밀도 밴딩 처리 덕분에 허리 둘레가 최대 4~5cm까지 늘어날 수 있다."

# 함수 실행 및 결과물 도출
final_html = update_html_alt_tags(sample_html, extracted_text)

print("=== ✨ 최종 완성된 HTML 코드 ===")
print(final_html)