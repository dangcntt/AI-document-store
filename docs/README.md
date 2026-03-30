# Hướng dẫn Kiểm thử và Triển khai (Deployment Guide)

## 1. Kiểm thử ở môi trường Local (Máy cá nhân)

Để chạy thử hệ thống AI Document Store, bạn cần 2 Terminal (Cửa sổ lệnh) riêng biệt cho Backend và Frontend.

**Bước 1: Chạy Backend (Cửa sổ 1)**
1. Mở terminal, trỏ vào thư mục `backend`:
   ```bash
   cd d:\AI-document-store\backend
   ```
2. Kích hoạt môi trường ảo Python:
   ```bash
   .\venv\Scripts\activate
   ```
3. Chạy server FastAPI:
   ```bash
   uvicorn main:app --reload
   ```
   *Backend sẽ khởi chạy ở địa chỉ: http://localhost:8000*

**Bước 2: Chạy Frontend (Cửa sổ 2)**
1. Mở terminal, trỏ vào thư mục `frontend`:
   ```bash
   cd d:\AI-document-store\frontend
   ```
2. Khởi chạy Vite server:
   ```bash
   npm run dev
   ```
   *Frontend sẽ hiện ở địa chỉ: http://localhost:5173*

Mở trình duyệt vào link Frontend, kéo thả 1 file PDF bất kỳ để xem hệ thống nhận dạng và tóm tắt qua màn hình hiển thị tuyệt đẹp!

---

## 2. Triển khai (Deploy) lên Internet miễn phí

### 2.1 Deploy Backend lên Render.com
1. Đẩy thư mục `backend` lên một repository trên Github.
2. Truy cập [Render.com](https://render.com), đăng nhập bằng Github, tạo một **Web Service** mới.
3. Chọn repo chứa `backend`.
4. Trong phần cài đặt của Render:
   - **Environment:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn main:app --host 0.0.0.0 --port $PORT`
5. Nhớ thêm biến môi trường (`Environment Variables`) vào Render bao gồm `MONGODB_URI` và `GEMINI_API_KEY`.
6. Nhấn Deploy và chờ Render cấp cho bạn một URL Backend (vd: `https://your-api.onrender.com`).

### 2.2 Deploy Frontend lên Vercel.com
*(Phải cập nhật lại link API Backend trước khi thực hiện)*
1. Hãy sửa `http://localhost:8000/upload` trong file `frontend/src/store/upload.js` thành link Render thực tế vừa nhận ở bước trên.
2. Đẩy thư mục `frontend` lên Github.
3. Truy cập [Vercel](https://vercel.com), thêm `Add New Project`.
4. Import Repo Frontend của bạn, Vercel sẽ tự động phát hiện đó là dự án Vite/Vue.js.
5. Nhấn Deploy, quá trình build sẽ diễn ra tự động thông qua lệnh `npm run build`. 
6. Hoàn tất! Bạn sẽ nhận được đường dẫn cho trang web của mình.

### 2.3 Xuất Mobile App (Android Studio / XCode)
Với Capacitor đã được cài đặt sẵn:
1. Chạy lệnh: `npm run build` ở thư mục frontend để xuất file web (`/dist`).
2. Đồng bộ giao diện với App bằng lệnh: `npx cap sync`.
3. Mở Android Studio hoặc XCode:
   - Android: `npx cap open android`
   - iOS: `npx cap open ios`
4. Cắm cáp điện thoại và bấm **Run (Play)** để test trực tiếp trên máy thật của bạn.
