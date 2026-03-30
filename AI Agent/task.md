# Danh sách công việc AI Document Store

- [ ] **Bước 1: Thiết lập Hạ tầng & Quét hệ thống**
  - [x] Kiểm tra phiên bản Python, Node.js, và npm.
  - [x] Thiết lập chuỗi kết nối MongoDB (sử dụng Local MongoDB).
  - [x] Cấu hình Gemini API Key (Đã điền vào .env).
- [ ] **Bước 2: Xây dựng cấu trúc thư mục (Project Scaffolding)**
  - [x] Tạo thư mục `/backend` cho FastAPI.
  - [x] Tạo thư mục `/frontend` cho Vue.js 3 & Capacitor.
  - [x] Tạo thư mục `/docs` cho tài liệu hướng dẫn.
  - [x] Tạo thư mục `/AI Agent` để lưu các bản kế hoạch.
- [ ] **Bước 3: Phát triển Backend (The Brain)**
  - [x] Khởi tạo FastAPI và các endpoint cơ bản.
  - [x] Xử lý file (PDF, Excel) bằng PyMuPDF và Pandas.
  - [x] Lưu trữ và truy xuất nội dung từ MongoDB.
  - [x] Tích hợp Gemini API để tóm tắt văn bản.
- [ ] **Bước 4: Phát triển Frontend (The Dashboard)**
  - [x] Khởi tạo dự án Vue.js 3.
  - [x] Xây dựng giao diện kéo thả upload file.
  - [x] Quản lý trạng thái (upload, xử lý) với Pinia.
  - [x] Render kết quả tóm tắt bằng Markdown.
- [ ] **Bước 5: Bọc App Mobile (Capacitor)**
  - [x] Cài đặt Capacitor vào frontend.
  - [x] Tích hợp các plugin Native (Camera, Filesystem).
  - [x] Khởi tạo thư mục build Android/iOS.
- [x] **Bước 6: Kiểm thử & Triển khai**
  - [x] Chạy uvicorn và npm test luồng hệ thống.
  - [x] Viết hướng dẫn deploy Backend (Render/Koyeb).
  - [x] Viết hướng dẫn deploy Frontend (Vercel).

- [x] **Bước 7: User Authentication & Data Isolation**
  - [x] **Backend Security**: Cài đặt `python-jose`, `passlib[bcrypt]`.
  - [x] **Backend API**: Viết file `auth.py` (Register, Login, Middleware).
  - [x] **Database Schema**: Cập nhật Database và `main.py` để sử dụng `owner_id`.
  - [x] **Frontend Core**: Dùng `vue-router`, tạo auth store, cài đặt Axios interceptors.
  - [x] **Frontend UI**: Xây dựng form Login & Register (dùng giao diện Glassmorphism).

- [x] **Bước 8: Chatbot & File Manager (ChatGPT Style)**
  - [x] **Backend Cập Nhật**: Sửa `/upload` thành dạng lưu trữ thuần (Fast Upload).
  - [x] **Backend API Mới**: Viết `GET /documents`, `DELETE /documents/{id}`, và `POST /chat`.
  - [x] **Frontend Modal/Store**: Xây dựng cửa sổ nhỏ (Modal) quản lý list file và component uploader.
  - [x] **Frontend Chat UI**: Đập đi xây lại `Dashboard.vue` thành giao diện Chatbot, làm thanh input chat & quản lý messages.

- [x] **Bước 9: Multi-Model LLM (Gemini + ChatGPT)**
  - [x] **Backend Cập Nhật**: Nâng cấp module `gemini.py`, tạo thêm `openai_api.py`, sửa `main.py` routing API gọi tuỳ chọn mô hình.
  - [x] **Dependencies**: Thêm `openai` & Bổ sung Key vào `.env`.
  - [x] **Frontend**: Xây dựng Drop-down Select Model ở Chat Header trong Dashboard.

- [x] **Bước 10: Quản lý Cấu Hình API Key User**
  - [x] **Backend Auth**: Viết API `GET /auth/keys` & `POST /auth/keys` lưu Key vào User Schema Mongo.
  - [x] **Backend Router**: Sửa logic `gemini.py`, `openai_api.py`, & `main.py` để ưu tiên xài Key của User, nếu không có mới lấy Key `.env`.
  - [x] **Frontend Settings**: Tạo `SettingsModal.vue`, thêm nút ⚙️ Cài đặt, cho phép lưu Key từ Dashboard.
