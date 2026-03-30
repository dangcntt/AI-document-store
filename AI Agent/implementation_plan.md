# Kế hoạch triển khai AI Document Store

Bản kế hoạch này trình bày toàn bộ quá trình phát triển hệ thống lưu trữ và phân tích tài liệu (AI Document Store). Hệ thống có khả năng trích xuất văn bản từ PDF/Excel, tóm tắt thông qua Gemini, lưu trữ lên MongoDB, và hiển thị qua giao diện đa nền tảng Vue.js/Capacitor.

## Cần người dùng cung cấp
- Chuỗi kết nối MongoDB Atlas (MongoDB Atlas Connection String).
- Mã API Key của Gemini 1.5 Flash.
- Sửa lỗi môi trường (cài đặt Python và cấu hình Execution Policy cho npm).

## Các thay đổi đề xuất

### 1. Thiết lập hạ tầng
- Lưu lại các biến môi trường cho Backend (MongoDB URI, Gemini Key).

### 2. Cấu trúc thư mục (Project Scaffolding)
- Dự án đặt tại `d:/AI-document-store`.
- Tạo thư mục `d:/AI-document-store/backend` (môi trường ảo Python và `requirements.txt`).
- Tạo thư mục `d:/AI-document-store/frontend` (Dự án Vue.js 3 và Vite).
- Tạo thư mục `d:/AI-document-store/docs` chứa tài liệu vận hành.
- **[MỚI]** Tạo thư mục `d:/AI-document-store/AI Agent` để lưu trữ mọi plan/tiến độ sau này.

### 3. Backend (FastAPI)
- Cài đặt FastAPI.
- Viết API upload file chấp nhận PDF và Excel.
- Dùng `PyMuPDF` (`fitz`) để trích xuất chữ từ PDF.
- Dùng `pandas` để đọc nội dung file Excel.
- Dùng `motor` (MongoDB async) kết nối tới DB, tránh đọc lại file đã xử lý.
- Gọi Google Generative AI (Gemini 1.5 Flash API) để lấy bản tóm tắt định dạng Markdown.

### 4. Frontend (Vue.js 3)
- Giao diện có khu vực kéo thả (Drag & Drop).
- Dùng `Pinia` quản lý trạng thái file đang xử lý đến khi hoàn thành.
- Dùng `markdown-it` để hiển thị text tóm tắt một cách chuẩn Markdown (có tiêu đề, list).

### 5. App Mobile (Capacitor)
- Thêm `@capacitor/core` và `@capacitor/cli` vào thư mục frontend.
- Kích hoạt plugin `@capacitor/camera` và `@capacitor/filesystem` để lấy quyền Native.
- Chạy `npx cap init` và chuẩn bị thư mục build Android và iOS.

### 6. Hướng dẫn Deploy
- Thêm script chạy local: `uvicorn` cho Backend, `npm run dev` cho Frontend.
- Soạn tài liệu đẩy Backend lên Render hoặc Koyeb (chi phí 0 đồng).
- Soạn tài liệu đẩy Frontend lên Vercel.

## Kế hoạch kiểm thử (Verification)
### Tự động
- Bắn curl test nhanh các endpoint khi vừa khởi tạo xong cấu trúc.

### Thủ công
- Chạy local server `uvicorn` và `npm run dev`.
- Mở Dashboard Vue, dùng chuột kéo thả 1 file PDF và 1 file Excel vào.
- Kiểm tra chữ trích xuất có chuẩn không.
- Kiểm tra tốc độ tự động tạo tóm tắt từ Gemini.
- Đảm bảo F5 lại trang, nội dung tự focus lại nhờ được đọc từ MongoDB.
