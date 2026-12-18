import cv2
import numpy as np
import requests
from io import BytesIO
from PIL import Image

def download_and_preprocess_image(image_url):
    print(f"[{image_url}] 다운로드 및 전처리를 시작합니다...\n")

    # 1. 이미지 URL에서 데이터 다운로드
    response = requests.get(image_url)
    
    # 2. PIL 라이브러리를 사용하여 이미지 파일 열기
    img_pil = Image.open(BytesIO(response.content))
    
    # 3. OpenCV에서 처리할 수 있도록 numpy 배열로 변환
    img_cv = np.array(img_pil)
    
    # 이미지가 RGB 형식인 경우 BGR(OpenCV 기본 형식)로 변환
    if len(img_cv.shape) == 3 and img_cv.shape[2] == 3:
        img_cv = cv2.cvtColor(img_cv, cv2.COLOR_RGB2BGR)

    # 4. 가우시안 블러 적용 (잡음 제거 및 부드럽게 만들기)
    # (5, 5)는 커널의 크기입니다. 필요에 따라 (3, 3)이나 (7, 7)로 조절할 수 있습니다.
    blurred_img = cv2.GaussianBlur(img_cv, (5, 5), 0)
    
    # 5. 결과 확인을 위해 이미지 저장
    cv2.imwrite("original_image.jpg", img_cv)
    cv2.imwrite("blurred_image.jpg", blurred_img)
    
    print("전처리가 완료되었습니다! 폴더에 저장된 'original_image.jpg'와 'blurred_image.jpg'를 비교해 보세요.")
    
    return blurred_img

# 테스트용 이미지 URL (1단계에서 찾은 src 값 중 하나를 여기에 직접 넣어보세요)
# 아래는 임의의 샘플 텍스트가 포함된 이미지 주소입니다.
sample_img_url = "https://dummyimage.com/500x200/000/fff&text=OpenCV+Test"

download_and_preprocess_image(sample_img_url)