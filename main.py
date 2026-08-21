import cv2
import numpy as np
import imutils

cap = cv2.VideoCapture('pingpong.mp4')

scoreA = 0  # Điểm bên trái
scoreB = 0  # Điểm bên phải
checkA = False
checkB = False

NET_X = 900  # Tọa độ X của lưới

while True:
    ret, frame = cap.read()
    if not ret or frame is None:
        break

    # 1. Làm mờ và chuyển hệ màu sang HSV
    blur = cv2.GaussianBlur(frame, (11, 11), 0)
    hsv = cv2.cvtColor(blur, cv2.COLOR_BGR2HSV)

    # 2. Ngưỡng lọc màu HSV (Cập nhật từ range_detector)
    lower = np.array([15, 130, 30])
    upper = np.array([85, 255, 255])

    # 3. Lọc mặt nạ và khử nhiễu
    mask = cv2.inRange(hsv, lower, upper)
    mask = cv2.erode(mask, None, iterations=2)
    mask = cv2.dilate(mask, None, iterations=2)

    # 4. Tìm đường bao quả bóng
    ball_cnts = cv2.findContours(mask.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    ball_cnts = imutils.grab_contours(ball_cnts)

    if len(ball_cnts) > 0:
        c = max(ball_cnts, key=cv2.contourArea)
        ((x, y), radius) = cv2.minEnclosingCircle(c)

        if radius > 10:
            # Vẽ đường bao quanh quả bóng
            cv2.circle(frame, (int(x), int(y)), int(radius), (0, 0, 255), 2)

            # Algorigthm đếm điểm khi bóng qua lưới
            if x < NET_X and not checkA:
                scoreB += 1
                checkA = True
                checkB = False

            if x > NET_X and not checkB:
                scoreA += 1
                checkB = True
                checkA = False

    # 5. Vẽ lưới và hiển thị tỉ số
    cv2.line(img=frame, pt1=(NET_X, 300), pt2=(NET_X, 700), color=(0, 0, 255), thickness=4)
    cv2.putText(img=frame, text=f"Score: {scoreA} / {scoreB}", org=(20, 50),
                fontFace=cv2.FONT_HERSHEY_SIMPLEX, fontScale=1.0, color=(0, 0, 255), thickness=2)

    cv2.imshow('Ping Pong Tracking', frame)

    if cv2.waitKey(50) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()