# 🏓 Dự Án Theo Dõi & Tính Điểm Bóng Bàn Tự Động (Ping Pong Ball Tracker)

Dự án sử dụng **Python** và thư viện thị giác máy tính **OpenCV** để nhận diện, theo dõi quỹ đạo của quả bóng bàn trong video và tự động đếm điểm khi quả bóng bay qua lưới.

---

## 📌 Mục Lục
1. [Giới Thiệu Tổng Quan](#-giới-thiệu-tổng-quan)
2. [Cấu Trúc Thư Mục](#-cấu-trúc-thư-mục)
3. [Cài Đặt & Chuẩn Bị](#-cài-đặt--chuẩn-bị)
4. [Hướng Dẫn Sử Dụng](#-hướng-dẫn-sử-dụng)
   - [Bước 1: Tinh chỉnh màu HSV với `range_detector.py`](#bước-1-tinh-chỉnh-màu-hsv-với-range_detectorpy)
   - [Bước 2: Chạy chương trình chính với `main.py`](#bước-2-chạy-chương-trình-chính-với-mainpy)
5. [Giải Thích Luồng Hoạt Động (Dành Cho Người Mới)](#-giải-thích-luồng-hoạt-động-dành-cho-người-mới)
6. [Tùy Chỉnh Nâng Cao](#-tùy-chỉnh-nâng-cao)

---

## 📖 Giới Thiệu Tổng Quan

Chương trình hoạt động dựa trên các bước xử lý ảnh cơ bản:
* **Lọc màu (Color Thresholding):** Sử dụng hệ màu **HSV** (Hue - Saturation - Value) để phân tách quả bóng khỏi hậu cảnh.
* **Khử nhiễu (Morphology):** Dùng kỹ thuật Erode (xói mòn) và Dilate (giãn nở) để loại bỏ các đốm nhiễu nhỏ.
* **Xác định vị trí bóng:** Tìm đường bao (Contour) lớn nhất và vẽ hình tròn bao quanh bóng.
* **Thuật toán tính điểm:** Theo dõi tọa độ $X$ của bóng khi đi qua vạch phân cách lưới (mặc định tại $X = 900$).

---

## 📂 Cấu Trúc Thư Mục

```text
├── pingpong.mp4         # (Bạn cần có) Video đầu vào trận bóng bàn
├── range_detector.py    # Công cụ điều chỉnh thanh trượt tìm dải màu HSV cho bóng
├── main.py              # Chương trình chính: nhận diện bóng và đếm điểm
└── README.md            # Tài liệu hướng dẫn sử dụng
```

---

## ⚙️ Cài Đặt & Chuẩn Bị

### 1. Yêu cầu hệ thống
* Đã cài đặt **Python 3.8+** trên máy tính.

### 2. Cài đặt các thư viện cần thiết
Mở Terminal / Command Prompt và chạy lệnh sau:

```bash
pip install opencv-python numpy
```

### 3. Chuẩn bị file video
* Đặt video bóng bàn của bạn vào cùng thư mục với tên là `pingpong.mp4` (hoặc đổi tên đường dẫn trong code nếu dùng file khác).

---

## 🚀 Hướng Dẫn Sử Dụng

### Bước 1: Tinh chỉnh màu HSV với `range_detector.py`

Mỗi video/môi trường có điều kiện ánh sáng và màu bóng khác nhau (bóng cam, bóng trắng...). File này giúp bạn tìm ra dải màu chuẩn nhất.

1. **Chạy file:**
   ```bash
   python range_detector.py
   ```
2. **Thao tác:**
   * Cửa sổ **Trackbars** hiển thị 6 thanh trượt: `H Min/Max` (màu sắc), `S Min/Max` (độ bão hòa), `V Min/Max` (độ sáng).
   * Kéo các thanh trượt sao cho ở cửa sổ **Binary Mask**, quả bóng hiện lên màu **trắng rõ nét**, còn các chi tiết khác xung quanh biến thành màu **đen**.
   * Nhấn phím **`Space` (Phím cách)** để tạm dừng/tiếp tục video tại khung hình có bóng rõ nhất để chỉnh.
   * Nhấn phím **`q`** để thoát khi đã vừa ý.
3. **Ghi lại giá trị:** Ghi nhớ 6 thông số `[H_Min, S_Min, V_Min]` và `[H_Max, S_Max, V_Max]`.

---

### Bước 2: Chạy chương trình chính với `main.py`

1. **Cập nhật ngưỡng màu (nếu có thay đổi ở Bước 1):**
   Mở file `main.py`, cập nhật lại dòng 10 - 11:
   ```python
   lower_hsv = np.array([H_Min, S_Min, V_Min])
   upper_hsv = np.array([H_Max, S_Max, V_Max])
   ```

2. **Chạy chương trình:**
   ```bash
   python main.py
   ```

3. **Quan sát kết quả:**
   * Video hiển thị vòng tròn đỏ bám theo quả bóng.
   * Vạch màu đỏ thẳng đứng biểu thị vị trí lưới ($X = 900$).
   * Khi bóng chuyển động từ bên phải sang trái hoặc ngược lại qua vạch đỏ, điểm số của **Score A** hoặc **Score B** sẽ tự động tăng lên.
   * Nhấn phím **`q`** để dừng chương trình.

---

## 🧠 Giải Thích Luồng Hoạt Động (Dành Cho Người Mới)

Dưới đây là sơ đồ từng bước xử lý trong `main.py`:

```mermaid
flowchart TD
    A[Đọc khung hình Frame từ Video] --> B[Làm mờ ảnh GaussianBlur để giảm nhiễu]
    B --> C[Chuyển hệ màu BGR sang HSV]
    C --> D[Lọc ngưỡng màu cv2.inRange tạo Binary Mask]
    D --> E[Khử đốm nhiễu bằng Erode & Dilate]
    E --> F[Tìm các đường bao Contours]
    F --> G{Có tìm thấy bóng?}
    G -- Có --> H[Lấy đường bao lớn nhất & vẽ vòng tròn bao quanh]
    H --> I[Kiểm tra tọa độ X so với vạch lưới X=900]
    I --> J[Cập nhật điểm Score A / Score B]
    G -- Không --> K[Hiển thị kết quả lên màn hình]
    J --> K
```

### Chi tiết các hàm quan trọng:
1. `cv2.GaussianBlur(frame, (11, 11), 0)`: Làm mờ nhẹ ảnh giúp viền màu của bóng mượt hơn và giảm bớt hạt nhiễu.
2. `cv2.cvtColor(blurred, cv2.COLOR_BGR2HSV)`: Đổi sang hệ màu HSV giúp việc bắt màu ổn định hơn rất nhiều so với RGB khi ánh sáng thay đổi.
3. `cv2.inRange(...)`: Giữ lại những điểm ảnh nằm trong khoảng màu đã chọn (chuyển thành màu trắng 255), các điểm ảnh còn lại thành màu đen (0).
4. `cv2.erode` & `cv2.dilate`: Loại bỏ các hạt bụi trắng li ti và lấp đầy các khoảng trống bên trong quả bóng.
5. `cv2.findContours`: Tìm các vùng màu trắng liền khối.
6. `cv2.minEnclosingCircle`: Tìm tâm `(cx, cy)` và bán kính `radius` nhỏ nhất chứa vừa quả bóng.

---

## 🛠 Tùy Chỉnh Nâng Cao

Nếu bạn sử dụng video khác hoặc góc quay khác, bạn có thể tinh chỉnh các thông số sau trong `main.py`:

| Thông số trong code | Ý nghĩa | Cách điều chỉnh |
| :--- | :--- | :--- |
| `video_path` | Đường dẫn file video | Đổi thành `"ten_video_cua_ban.mp4"` hoặc số `0` nếu dùng Webcam |
| `radius > 10` | Bán kính tối thiểu của bóng | Tăng/giảm để tránh nhận diện nhầm các vật thể nhỏ khác |
| `cx < 900` | Tọa độ $X$ của vạch lưới | Tăng/giảm tọa độ X tùy theo vị trí lưới trên video thực tế |
| `cv2.line(frame, (900, 300), (900, 700), ...)` | Tọa độ vẽ vạch lưới | Đổi điểm bắt đầu `(X, Y_đầu)` và kết thúc `(X, Y_cuối)` |
| `cv2.waitKey(30)` | Tốc độ phát video (ms) | Giảm xuống (ví dụ `10`) để chạy nhanh hơn, tăng lên (`50`) để chạy chậm lại |

---

Chúc bạn thực hành và làm quen với OpenCV thành công! 🎉
