# Hướng dẫn Đưa Ứng Dụng Lên Mạng (Deploy Thực Tế)

Để bạn bè hay khách hàng có thể sử dụng AI Chatbot thông qua Internet (thay vì chỉ chạy trên máy tính cá nhân), bạn cần đưa 2 cục là **Backend** và **Frontend** lên Internet. Và tuyệt vời thay, cả 2 bước này đều **MIỄN PHÍ!**

---

## Phần 1: Deploy Backend (Trái Tim 🧠) lên Máy Chủ Đám Mây

Backend (FastAPI, Python) cần một máy chủ liên tục hoạt động.

### Dùng dịch vụ Render.com (Khuyên dùng và Dễ nhất)
1. **Truy cập:** Tạo tài khoản trên [Render.com](https://render.com). Đăng nhập bằng tài khoản Github.
2. Trên máy tính của bạn, dùng Git để đẩy toàn bộ thư mục `backend` lên một kho chứa (Repository) Github riêng (ví dụ đặt tên là `AI-document-backend`).
3. Quay lại trang quản lý Render, bấm nút **New +** > Chọn **Web Service**.
4. Chọn **Build and deploy from a Git repository**, liên kết tài khoản Github và chọn Repo bạn vừa tải lên.
5. **Cấu hình thông số trên Render cho đúng:**
   - **Language/Environment:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn main:app --host 0.0.0.0 --port $PORT`
6. **Thêm Environment Variables (Rất quan trọng):**
   - Click nút `Advanced`, bấm nút `Add Environment Variable`:
   - Mạng Internet không hiểu được `localhost`. Vì thế, bạn phải vào [MongoDB Atlas](https://mongodb.com), tạo 1 database đám mây free, lấy Link (Connection String). Xong Tạo biến tên là `MONGODB_URI`, truyền Link đó vào. 
   - Thêm `GEMINI_API_KEY`: Bỏ Google Key vào để hệ thống cấp quyền khi User lười không nhập Key riêng.
   - Thêm `OPENAI_API_KEY`: Bỏ dòng ChatGPT Key của bạn vào.
7. Nhấn **Deploy Web Service** và lấy 1 tách cà phê. Đợi 2-3 phút.
8. Render sẽ cài đặt và cấp cho bạn một cái link Backend (ví dụ: `https://ai-doc-backend-12ab.onrender.com`). Hãy COPY nó!

---

## Phần 2: Deploy Frontend (Giao Diện 👩‍💻) lên Vercel.com

Frontend Vue.js rất nhẹ, tải xuống và render ngay trên trình duyệt nên đẩy lên nền tảng chuyên biệt như Vercel tốc độ siêu tốc.

1. **Chuẩn bị:** Đẩy thư mục `frontend` của bạn lên một Repository Github (VD: `AI-document-web`). Đừng đẩy chung với thư mục backend nhé.
2. **Truy cập:** Tạo tài khoản [Vercel.com](https://vercel.com).
3. Bấm **Add New...** > **Project** và chọn cái kho chứa Frontend của bạn.
4. Nó tự nhận diện đây là Framework `Vite`.
5. Bấm vào phần Cài đặt biến môi trường **Environment Variables**:
   - Thêm Name (Tên biến): `VITE_API_URL`
   - Value (Giá trị): `https://ai-doc-backend-12ab.onrender.com` (chính là đường link ở Phần 1). Bỏ đi dấu gạch chéo `/` ở cuối nếu có.
6. Bấm nút **Deploy!**
7. Vercel sẽ lo hết mọi thứ! Cuối cùng nó nhả ra cho bạn 1 đường link ví dụ `https://ai-doc-store.vercel.app`. Và XONG! Bạn có thể lấy điện thoại bấm vào đường link đó dùng ngay.

> [!WARNING]
> Mọi người đều có thể truy cập đường link Vercel của bạn để sử dụng AI, nhưng nếu họ không nhập Key thì hệ thống sẽ trừ tiền vào Key GPT/Gemini gốc mà bạn khai báo ở Render. Vậy nên hãy dặn người dùng Cấu hình API Key của riêng họ ở nút `⚙️ Cài đặt`!
