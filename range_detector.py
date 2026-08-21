import cv2
import numpy as np

def nothing(x):
    pass

# 1. Tạo cửa sổ thanh trượt
cv2.namedWindow("Trackbars")
cv2.createTrackbar("H Min", "Trackbars", 15, 179, nothing)
cv2.createTrackbar("S Min", "Trackbars", 130, 255, nothing)
cv2.createTrackbar("V Min", "Trackbars", 30, 255, nothing)
cv2.createTrackbar("H Max", "Trackbars", 85, 179, nothing)
cv2.createTrackbar("S Max", "Trackbars", 255, 255, nothing)
cv2.createTrackbar("V Max", "Trackbars", 255, 255, nothing)

cap = cv2.VideoCapture('pingpong.mp4')

while True:
    ret, frame = cap.read()
    if not ret or frame is None:
        cap.set(cv2.CAP_PROP_POS_FRAMES, 0) 
        continue

    # Thu nhỏ ảnh cho gọn màn hình
    frame = cv2.resize(frame, (600, 400))

    # Xử lý màu HSV
    blur = cv2.GaussianBlur(frame, (11, 11), 0)
    hsv = cv2.cvtColor(blur, cv2.COLOR_BGR2HSV)

    # Đọc giá trị thanh trượt
    h_min = cv2.getTrackbarPos("H Min", "Trackbars")
    s_min = cv2.getTrackbarPos("S Min", "Trackbars")
    v_min = cv2.getTrackbarPos("V Min", "Trackbars")
    h_max = cv2.getTrackbarPos("H Max", "Trackbars")
    s_max = cv2.getTrackbarPos("S Max", "Trackbars")
    v_max = cv2.getTrackbarPos("V Max", "Trackbars")

    lower = np.array([h_min, s_min, v_min])
    upper = np.array([h_max, s_max, v_max])

    # Tạo ảnh trắng đen (Mask)
    mask = cv2.inRange(hsv, lower, upper)

    # --- CHỈ HIỂN THỊ 2 CỬA SỔ NÀY KÈM THANH TRƯỢT ---
    cv2.imshow("Original Frame", frame)
    cv2.imshow("Binary Mask", mask)
    
    # Đã xóa dòng cv2.imshow("Filtered Result", result) ở đây

    if cv2.waitKey(30) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()