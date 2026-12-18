import cv2
import mediapipe as mp
import serial
import time
import numpy as np
import math

# 1. 시리얼 통신 설정
port = 'COM7'
baudrate = 9600
try:
    ser = serial.Serial(port, baudrate, timeout=1)
    print("🔄 아두이노 연결 대기 중... (3초)")
    time.sleep(3)
    print("✅ 연결 완료! 빈손 제어를 시작합니다.")
except Exception as e:
    print(f"통신 오류: {e}")
    exit()

# 2. MediaPipe 초기화 (여기서 에러 나지 않도록 표준 방식 적용)
mp_drawing = mp.solutions.drawing_utils
mp_hands = mp.solutions.hands

# 카메라 켜기
cap = cv2.VideoCapture(0)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

last_send_time = time.time()
target_base, target_arm1, target_arm2, target_grip = 90, 90, 90, 5

# 3. MediaPipe 손 추적 시작
with mp_hands.Hands(
    max_num_hands=1, # 손 1개만 인식
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7) as hands:

    while cap.isOpened():
        success, image = cap.read()
        if not success: break

        # 직관적 조작을 위해 거울 모드(좌우 반전) 및 RGB 변환
        image = cv2.flip(image, 1)
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        
        # 손 인식 수행
        results = hands.process(image_rgb)

        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                # 화면에 손가락 뼈대 그리기
                mp_drawing.draw_landmarks(image, hand_landmarks, mp_hands.HAND_CONNECTIONS)
                
                # --- [1] X, Y 제어: 손바닥 중앙(9번 관절) 추적 ---
                cx = int(hand_landmarks.landmark[9].x * width)
                cy = int(hand_landmarks.landmark[9].y * height)
                
                target_base = int(np.interp(cx, [0, width], [180, 0]))
                target_arm1 = int(np.interp(cy, [0, height], [30, 120]))
                
                # --- [2] Z축 제어: 손목(0번)과 중지(12번)의 거리 ---
                wrist_y = hand_landmarks.landmark[0].y * height
                middle_y = hand_landmarks.landmark[12].y * height
                hand_size = abs(wrist_y - middle_y)
                
                # 손이 커지면(가까우면) 팔 접고, 작아지면(멀면) 팔 뻗음
                target_arm2 = int(np.interp(hand_size, [50, 250], [120, 50]))
                
                # --- [3] 그립 제어: 엄지(4번)와 검지(8번) 맞대기(Pinch) ---
                thumb_x = hand_landmarks.landmark[4].x * width
                thumb_y = hand_landmarks.landmark[4].y * height
                index_x = hand_landmarks.landmark[8].x * width
                index_y = hand_landmarks.landmark[8].y * height
                
                # 두 손가락 사이의 거리 계산
                pinch_dist = math.hypot(index_x - thumb_x, index_y - thumb_y)
                
                if pinch_dist < 40: # 손가락을 꼬집으면
                    target_grip = 50 # 잡기
                    cv2.putText(image, "GRAB!", (cx, cy - 50), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 3)
                else:
                    target_grip = 5  # 놓기

                # 시각 효과
                cv2.circle(image, (cx, cy), 8, (255, 0, 0), cv2.FILLED)
                cv2.putText(image, f"Pinch: {int(pinch_dist)}", (20, 70), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        else:
            # 손이 화면에서 사라지면 기본 대기 자세로
            target_base, target_arm1, target_arm2, target_grip = 90, 90, 90, 5
            cv2.putText(image, "STANDBY", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (100, 100, 100), 2)

        # 4. 하드웨어 보호 가동 범위 설정
        target_base = max(0, min(180, target_base))
        target_arm1 = max(30, min(120, target_arm1))
        target_arm2 = max(30, min(120, target_arm2))
        target_grip = max(5, min(50, target_grip))

        # 5. 아두이노 데이터 전송 (0.1초 딜레이)
        if time.time() - last_send_time > 0.1:
            command = f"{target_base},{target_arm1},{target_arm2},{target_grip}\n"
            ser.write(command.encode('utf-8'))
            last_send_time = time.time()

        cv2.imshow('MediaPipe Robot Control', image)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cap.release()
ser.close()
cv2.destroyAllWindows()