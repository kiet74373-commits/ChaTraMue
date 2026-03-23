# ChaTraMue Vietnam - Flask Web Application

Ứng dụng web bán trà Thái được xây dựng với Flask framework, MySQL database (XAMPP), và Bootstrap frontend.

## Tính năng chính

### 🍃 Người dùng
- **Đăng ký/Đăng nhập**: Hệ thống authentication với Flask-Login
- **Xem sản phẩm**: Danh sách và chi tiết sản phẩm trà
- **Giỏ hàng**: Thêm, xóa, cập nhật sản phẩm
- **Đặt hàng**: Checkout với thông tin giao hàng
- **Quản lý tài khoản**: Cập nhật thông tin cá nhân

### 🛠 Chức năng web
- **CRUD Operations**: Create, Read, Update, Delete cho tất cả entities
- **Form Validation**: Validation phía client và server
- **Session Management**: Quản lý session và giỏ hàng
- **Database Integration**: MySQL với SQLAlchemy ORM
- **Responsive Design**: Bootstrap 5 responsive UI
- **Security**: Password hashing, CSRF protection

## Yêu cầu hệ thống

- Python 3.8+
- XAMPP (Apache + MySQL)
- Trình duyệt web hiện đại

## Cài đặt và chạy

### Bước 1: Chuẩn bị môi trường
```bash
# Tạo virtual environment (khuyến nghị)
python -m venv venv
venv\Scripts\activate  # Windows

# Cài đặt dependencies
pip install -r requirements.txt
```

### Bước 2: Cấu hình database
1. Mở XAMPP Control Panel
2. Start Apache và MySQL services
3. Mở phpMyAdmin (http://localhost/phpmyadmin)
4. Import file `init_database.sql` để tạo database và dữ liệu mẫu

### Bước 3: Cấu hình môi trường
Chỉnh sửa file `.env` nếu cần:
```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=
DB_NAME=chatramue_db
DB_PORT=3306
SECRET_KEY=your-secret-key-here
```

### Bước 4: Chạy ứng dụng
```bash
# Cách 1: Chạy trực tiếp
python app.py

# Cách 2: Sử dụng file batch (Windows)
run.bat
```

Ứng dụng sẽ chạy tại: http://127.0.0.1:5000

## Cấu trúc dự án

```
flask-web-app/
├── app.py                 # File chính của Flask app
├── config.py             # Cấu hình ứng dụng
├── models.py             # Database models (SQLAlchemy)
├── requirements.txt      # Python dependencies
├── init_database.sql     # Script khởi tạo database
├── .env                  # Environment variables
├── run.bat              # Script chạy ứng dụng (Windows)
├── routes/              # Blueprint routes
│   ├── __init__.py
│   ├── main.py          # Main routes (trang chủ, sản phẩm)
│   ├── auth.py          # Authentication routes
│   └── api.py           # API endpoints
├── templates/           # Jinja2 templates
│   ├── base.html        # Base template
│   ├── home.html        # Trang chủ
│   ├── products.html    # Danh sách sản phẩm
│   ├── cart.html        # Giỏ hàng
│   └── auth/           # Authentication templates
│       ├── login.html
│       └── register.html
└── static/             # Static files
    ├── css/
    │   └── style.css    # Custom styles
    ├── js/
    │   └── main.js      # JavaScript functionality
    └── images/          # Product images
```

## Database Schema

### Bảng chính:
- **users**: Thông tin người dùng
- **products**: Sản phẩm trà
- **orders**: Đơn hàng
- **order_items**: Chi tiết đơn hàng
- **toppings**: Topping cho trà

### Bảng phụ:
- **ice_options**: Tùy chọn đá
- **sugar_options**: Tùy chọn đường
- **size_options**: Tùy chọn size
- **banner_images**: Hình ảnh banner

## Tài khoản mặc định

**Admin:**
- Email: admin@chatramue.com
- Password: admin123

## API Endpoints

### Public API
- `GET /api/products` - Lấy danh sách sản phẩm
- `GET /api/products/<id>` - Chi tiết sản phẩm
- `GET /api/toppings` - Danh sách topping
- `GET /api/options` - Tùy chọn (ice, sugar, size)
- `GET /api/search?q=<query>` - Tìm kiếm sản phẩm

### Protected API (cần đăng nhập)
- `GET /api/orders` - Đơn hàng của user
- `GET /api/orders/<id>` - Chi tiết đơn hàng

## Routing và HTTP Requests

### Main Routes
- `GET /` - Trang chủ
- `GET /products` - Danh sách sản phẩm
- `GET /product/<slug>` - Chi tiết sản phẩm
- `GET /cart` - Giỏ hàng
- `POST /add-to-cart` - Thêm vào giỏ hàng
- `POST /update-cart` - Cập nhật giỏ hàng

### Auth Routes
- `GET|POST /auth/login` - Đăng nhập
- `GET|POST /auth/register` - Đăng ký
- `GET /auth/logout` - Đăng xuất

### Protected Routes (cần đăng nhập)
- `GET /checkout` - Trang thanh toán
- `POST /place-order` - Đặt hàng
- `GET /profile` - Thông tin cá nhân

## Form Validation

### Client-side Validation (JavaScript)
- Email format validation
- Password confirmation matching
- Required field validation
- Phone number format (Vietnamese)

### Server-side Validation (Python)
- Email format và uniqueness
- Password strength (min 6 characters)
- Phone number format validation
- Input sanitization
- CSRF protection

## Deployment

### Development
```bash
python app.py
# Chạy trên http://127.0.0.1:5000 với debug=True
```

### Production (Heroku/PythonAnywhere)
1. Update production environment variables
2. Set `FLASK_ENV=production`
3. Use production database
4. Configure web server (Gunicorn)

## Bảo mật

- Password hashing với Werkzeug
- Session management với Flask-Login
- CSRF protection với Flask-WTF
- Input sanitization
- SQL injection protection với SQLAlchemy ORM

## Troubleshooting

### Lỗi thường gặp:

1. **Database connection error**
   - Kiểm tra XAMPP MySQL đã chạy chưa
   - Verify database credentials trong `.env`

2. **Import error**
   - Kiểm tra virtual environment đã activate
   - Cài đặt lại dependencies: `pip install -r requirements.txt`

3. **Template not found**
   - Kiểm tra đường dẫn templates folder
   - Verify template file names

4. **Static files not loading**
   - Kiểm tra đường dẫn static folder
   - Verify file permissions

## Liên hệ

- Email: admin@chatramue.com
- GitHub: [Repository Link]

---


