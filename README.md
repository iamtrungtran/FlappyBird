# Flappy Bird (Python & Pygame)

Trò chơi **Flappy Bird** cổ điển được viết bằng Python sử dụng thư viện `pygame`, có thêm cơ chế **3 mạng (Hearts)** giúp người chơi có thêm cơ hội tiếp tục khi va chạm.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Pygame](https://img.shields.io/badge/Pygame-2.5%2B-green)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![License](https://img.shields.io/badge/License-MIT-yellow)

## Tính năng

- Điều khiển mượt mà ở tốc độ **120 FPS** (độ phân giải `576 × 1024`).
- Hệ thống **3 mạng (`Hearts`)**: mỗi lần va chạm ống hoặc sàn sẽ mất 1 mạng và hồi sinh tại vị trí an toàn; hết mạng sẽ chuyển sang màn hình **Game Over**.
- Hệ thống tính điểm (`Score`) kèm hiệu ứng âm thanh khi vỗ cánh, ghi điểm, va chạm và kết thúc.
- Hỗ trợ điều khiển bằng cả **bàn phím** và **chuột**.
- Hỗ trợ chạy trực tiếp bằng file **`.exe` trên Windows** mà không cần cài đặt Python.

## Hướng dẫn điều khiển

| Thao tác | Phím / Chuột |
| --- | --- |
| Cho chim bay lên | `Space` hoặc `Chuột trái` |
| Chơi lại khi Game Over | `Enter` |
| Thoát game | Đóng cửa sổ game (`X`) |

## Cách chơi

### Cách 1: Tải file `.exe` (Khuyên dùng cho Windows)

Không cần cài đặt Python hay bất kỳ thư viện nào:

1. Truy cập trang [**Releases**](https://github.com/iamtrungtran/FlappyBird/releases).
2. Tải file `FlappyBird.exe` từ bản phát hành mới nhất.
3. Mở file `FlappyBird.exe` và chơi ngay.

> **Lưu ý:** Windows Defender SmartScreen có thể hiển thị cảnh báo với file `.exe` chưa ký số. Chọn **More info → Run anyway** để chạy.

### Cách 2: Chạy từ mã nguồn

Yêu cầu: **Python 3.8+**

```bash
# 1. Tải mã nguồn về máy
git clone https://github.com/iamtrungtran/FlappyBird.git
cd FlappyBird

# 2. (Tuỳ chọn) Tạo môi trường ảo
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate

# 3. Cài đặt thư viện cần thiết
pip install -r requirements.txt

# 4. Chạy game
python main.py
```

## Tự đóng gói file `.exe` (Windows)

Nếu bạn muốn tự xuất file `.exe` trên máy Windows từ mã nguồn:

```bash
pip install -r requirements.txt pyinstaller pillow
pyinstaller --onefile --windowed --name FlappyBird --icon=sprites/icon.png --add-data "sprites;sprites" --add-data "audio;audio" main.py
```

File thực thi sẽ được tạo tại `dist/FlappyBird.exe`.

## Cấu trúc dự án

```text
FlappyBird/
├── .github/
│   └── workflows/
│       └── build-release.yml  # Tự động build .exe và tạo GitHub Release
├── audio/                     # Hiệu ứng âm thanh (.wav, .ogg)
├── sprites/                   # Hình ảnh nhân vật, ống, nền, biểu tượng
├── main.py                    # Mã nguồn chính của game
├── requirements.txt           # Danh sách thư viện Python cần cài đặt
├── .gitignore                 # Bỏ qua file tạm và thư mục build/dist
├── LICENSE                    # Giấy phép MIT
└── README.md                  # Tài liệu giới thiệu dự án
```

## Giấy phép

Dự án được phát hành theo giấy phép [MIT](LICENSE).
