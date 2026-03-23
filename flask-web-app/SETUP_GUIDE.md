# HƯỚNG DẪN SETUP VÀ CHẠY ỨNG DỤNG CHATRAMUE FLASK

## Bước 1: Cài đặt và cấu hình XAMPP

### 1.1. Tải và cài đặt XAMPP
- Tải XAMPP từ: https://www.apachefriends.org/download.html
- Chọn phiên bản Windows
- Cài đặt vào thư mục mặc định (C:\xampp)

### 1.2. Khởi động XAMPP
1. Mở XAMPP Control Panel với quyền Administrator
2. Start service **Apache**
3. Start service **MySQL**
4. Kiểm tra Apache đã chạy tại: http://localhost
5. Kiểm tra phpMyAdmin tại: http://localhost/phpmyadmin

## Bước 2: Tạo database

### 2.1. Tạo database qua phpMyAdmin
1. Mở http://localhost/phpmyadmin
2. Click "New" bên trái
3. Tạo database tên: `chatramue_db`
4. Charset: `utf8mb4_unicode_ci`

### 2.2. Import dữ liệu
1. Click vào database `chatramue_db` vừa tạo
2. Click tab "Import"
3. Chọn file `init_database.sql` trong thư mục project
4. Click "Go" để import

**Hoặc chạy SQL script trực tiếp:**
```sql
-- Copy toàn bộ nội dung file init_database.sql và paste vào SQL tab
```

## Bước 3: Cài đặt Python packages

### 3.1. Mở Command Prompt/PowerShell
```bash
# Điều hướng đến thư mục project
cd f:\GDU\GK-Python\flask-web-app

# Cài đặt packages (đã được cài sẵn)
pip install -r requirements.txt
```

## Bước 4: Cấu hình môi trường

### 4.1. Kiểm tra file .env
Đảm bảo file `.env` có nội dung:
```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=
DB_NAME=chatramue_db
DB_PORT=3306
SECRET_KEY=your-secret-key-here
FLASK_ENV=development
FLASK_DEBUG=True
```

## Bước 5: Chạy ứng dụng

### Cách 1: Chạy bằng Python
```bash
cd f:\GDU\GK-Python\flask-web-app
python app.py
```

### Cách 2: Chạy bằng file batch
```bash
# Double click file run.bat
# Hoặc chạy trong Command Prompt:
run.bat
```

## Bước 6: Truy cập ứng dụng

1. Mở trình duyệt web
2. Truy cập: http://127.0.0.1:5000 hoặc http://localhost:5000

## Tài khoản mặc định

**Tài khoản Admin:**
- Email: admin@chatramue.com  
- Password: admin123

## Các chức năng chính

### 🏠 Trang chủ
- Hiển thị banner slider
- Sản phẩm nổi bật
- Thông tin về ChaTraMue

### 🛍️ Sản phẩm
- Xem danh sách sản phẩm
- Lọc theo danh mục
- Tìm kiếm sản phẩm
- Xem chi tiết sản phẩm

### 🛒 Giỏ hàng
- Thêm sản phẩm vào giỏ
- Tùy chỉnh size, đá, đường, topping
- Cập nhật số lượng
- Xóa sản phẩm

### 👤 Tài khoản
- Đăng ký tài khoản mới
- Đăng nhập/Đăng xuất
- Quản lý thông tin cá nhân
- Lịch sử đơn hàng

### 📦 Đặt hàng
- Checkout giỏ hàng
- Nhập thông tin giao hàng
- Xác nhận đơn hàng

## Troubleshooting

### ❌ Lỗi kết nối database
**Triệu chứng:** `Can't connect to MySQL server`
**Giải pháp:**
1. Kiểm tra XAMPP MySQL đã chạy
2. Kiểm tra port 3306 không bị block
3. Restart XAMPP services

### ❌ Lỗi import module
**Triệu chứng:** `ModuleNotFoundError: No module named 'flask'`
**Giải pháp:**
```bash
pip install -r requirements.txt
```

### ❌ Lỗi database không tồn tại
**Triệu chứng:** `Unknown database 'chatramue_db'`
**Giải pháp:**
1. Tạo lại database trong phpMyAdmin
2. Import lại file `init_database.sql`

### ❌ Lỗi port đã được sử dụng
**Triệu chứng:** `Address already in use`
**Giải pháp:**
1. Tắt các ứng dụng đang chạy port 5000
2. Hoặc thay đổi port trong `app.py`: `app.run(port=5001)`

### ❌ Static files không load
**Triệu chứng:** CSS/JS/Images không hiển thị
**Giải pháp:**
1. Kiểm tra thư mục static/
2. Restart Flask application

## Demo Video/Screenshots

### Trang chủ
- Banner slider với hình ảnh sản phẩm
- Grid sản phẩm nổi bật
- Footer với thông tin liên hệ

### Trang sản phẩm
- Sidebar filter theo danh mục
- Search box tìm kiếm
- Product cards responsive

### Trang đăng ký/đăng nhập
- Form validation real-time
- Error messages tiếng Việt
- Responsive design

### Giỏ hàng và checkout
- Quản lý sản phẩm trong giỏ
- Tính toán tổng tiền tự động
- Form thông tin giao hàng

## Kết luận

Ứng dụng ChaTraMue Flask đã hoàn thành đầy đủ các yêu cầu:

✅ **Flask Framework**: Web application với Flask, SQLAlchemy, Flask-Login  
✅ **MySQL Database**: Kết nối XAMPP MySQL với các bảng đầy đủ  
✅ **CRUD Operations**: Create, Read, Update, Delete cho tất cả entities  
✅ **Authentication**: Đăng ký, đăng nhập, phân quyền  
✅ **Form Validation**: Client-side và server-side validation  
✅ **Routing & HTTP**: URL routing và xử lý HTTP requests  
✅ **Templates**: HTML templates với Jinja2  
✅ **Static Files**: CSS, JavaScript, Images  
✅ **Session Management**: Giỏ hàng và user session  
✅ **Security**: Password hashing, CSRF protection  

Ứng dụng sẵn sàng để demo và có thể mở rộng thêm nhiều tính năng khác!
