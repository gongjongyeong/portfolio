import cv2
import pytesseract

# 중요: Tesseract 엔진이 설치된 실제 경로를 지정해주어야 합니다. 
# (본인의 컴퓨터에 설치된 경로가 다르다면 아래 경로를 수정해 주세요)
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def extract_text_from_image(image_path):
    print(f"[{image_path}] 이미지에서 텍스트 추출을 시작합니다...\n")
    
    # 1. 전처리된 이미지를 OpenCV로 불러옵니다.
    img = cv2.imread(image_path)
    
    if img is None:
        print("이미지 파일을 찾을 수 없습니다. 2단계에서 이미지가 잘 저장되었는지 확인해 주세요.")
        return
    
    # 2. pytesseract 모듈의 image_to_string 함수에 전달하여 텍스트를 추출합니다. [cite: 141]
    # lang='eng+kor' 옵션을 주어 영어와 한글을 모두 인식하게 합니다.
    extracted_text = pytesseract.image_to_string(img, lang='eng+kor')
    
    print("=== 🎯 AI가 인식한 텍스트 결과 ===")
    
    # 인식된 텍스트가 반환됩니다. [cite: 142]
    # 빈 문자열인지 확인하기 위해 strip()을 사용합니다.
    if extracted_text.strip():
        print(extracted_text.strip())
    else:
        print("텍스트를 인식하지 못했습니다.")
        
    print("==================================\n")
    
    return extracted_text

# 2단계에서 생성된 전처리 이미지를 불러옵니다.
extract_text_from_image("blurred_image.jpg")