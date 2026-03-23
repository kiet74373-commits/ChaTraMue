-- Tạo database cho ChaTraMue
CREATE DATABASE IF NOT EXISTS chatramue_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- Sử dụng database
USE chatramue_db;

-- Tạo bảng users
CREATE TABLE IF NOT EXISTS users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    full_name VARCHAR(100) NOT NULL,
    phone VARCHAR(20),
    address TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Tạo bảng products
CREATE TABLE IF NOT EXISTS products (
    id INT PRIMARY KEY AUTO_INCREMENT,
    slug VARCHAR(100) UNIQUE NOT NULL,
    name VARCHAR(100) NOT NULL,
    price INT NOT NULL,
    image VARCHAR(255) NOT NULL,
    description TEXT,
    category VARCHAR(50) NOT NULL,
    featured BOOLEAN DEFAULT FALSE,
    available_toppings TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Tạo bảng toppings
CREATE TABLE IF NOT EXISTS toppings (
    id VARCHAR(50) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price INT NOT NULL
);

-- Tạo bảng orders
CREATE TABLE IF NOT EXISTS orders (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    total INT NOT NULL,
    customer_info TEXT NOT NULL,
    order_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(20) DEFAULT 'pending',
    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- Tạo bảng order_items
CREATE TABLE IF NOT EXISTS order_items (
    id INT PRIMARY KEY AUTO_INCREMENT,
    order_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL,
    price INT NOT NULL,
    size VARCHAR(10) DEFAULT 'M',
    ice_level INT DEFAULT 50,
    sugar_level INT DEFAULT 50,
    selected_toppings TEXT,
    toppings_price INT DEFAULT 0,
    total_price INT NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders(id),
    FOREIGN KEY (product_id) REFERENCES products(id)
);

-- Tạo bảng ice_options
CREATE TABLE IF NOT EXISTS ice_options (
    id VARCHAR(50) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    value INT NOT NULL
);

-- Tạo bảng sugar_options
CREATE TABLE IF NOT EXISTS sugar_options (
    id VARCHAR(50) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    value INT NOT NULL
);

-- Tạo bảng size_options
CREATE TABLE IF NOT EXISTS size_options (
    id VARCHAR(50) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    value VARCHAR(10) NOT NULL,
    price_multiplier FLOAT NOT NULL DEFAULT 1.0
);

-- Tạo bảng banner_images
CREATE TABLE IF NOT EXISTS banner_images (
    id INT PRIMARY KEY AUTO_INCREMENT,
    src VARCHAR(255) NOT NULL,
    alt VARCHAR(255)
);

-- Thêm user admin mặc định
INSERT IGNORE INTO users (email, password_hash, full_name, phone, address) 
VALUES ('admin@chatramue.com', 'scrypt:32768:8:1$KX8QJxHJhPqGNjZC$ef6defb13062ce12e5a0fd1c4c80b8bb39e1f0c82b85c385c6495a79d1f2c3c9fdc0d4b8877e7f3d0c9a6e4c3d7fa8b5e8e5d6a3b5d0c4e6f2a7c8b9e4d1f3a2c', 'Administrator', '0123456789', '123 Đường ABC, Quận 1, TP.HCM');

-- Insert sample data if tables are empty
-- Sản phẩm
INSERT IGNORE INTO products (id, slug, name, price, image, description, category, featured, available_toppings) VALUES
(1, 'tra-sua-thai-do', 'Trà sữa Thái đỏ', 45000, '/images/005_d5c43865-bc4f-4834-b533-79860c70e26b_300x300.png', 'Hỗn hợp trà đỏ của ChaTraMue được trồng và thu hoạch độc quyền từ các vùng núi mát mẻ ở Thái Lan.', 'tra-sua', TRUE, '["bubble","crystal","jelly","pudding","coconut"]'),
(2, 'tra-sua-thai-xanh', 'Trà sữa Thái xanh', 45000, '/images/GREEN_TEA_MIX_BAG_300x300.png', 'Hỗn hợp trà xanh của ChaTraMue được trồng và thu hoạch độc quyền từ các vùng núi mát mẻ ở Thái Lan.', 'tra-sua', TRUE, '["bubble","crystal","jelly","pudding","coconut"]'),
(3, 'tra-sua-hoa-hong', 'Trà sữa Hoa Hồng', 48000, '/images/Rose_300x300.png', 'Sự kết hợp hoàn hảo giữa trà đen cao cấp và hương hoa hồng tự nhiên.', 'tra-sua', FALSE, '["bubble","crystal","jelly","pudding","aloe"]'),
(4, 'tra-oolong', 'Trà Ô Long', 52000, '/images/OOLONG_BOX_FRONT_1024x1024@2x.webp', 'Trà Ô Long truyền thống với hương vị đậm đà.', 'tra-truyen-thong', TRUE, '["matcha-jelly","aloe"]'),
(5, 'tra-chanh', 'Trà chanh mật ong', 35000, '/images/Trà chanh.jpg', 'Sự kết hợp tuyệt vời giữa trà đen thơm ngon, chanh tươi và mật ong nguyên chất.', 'tra-trai-cay', TRUE, '["jelly","aloe","coconut"]'),
(6, 'tra-hoa-nhai', 'Trà hoa nhài', 42000, '/images/Jamine_Butterfly_Pea_Tea_Pack002_300x300.png', 'Trà hoa nhài với hương thơm dịu nhẹ, thanh mát.', 'tra-hoa', FALSE, '["matcha-jelly","aloe","coconut"]');

-- Toppings
INSERT IGNORE INTO toppings (id, name, price) VALUES
('bubble', 'Trân châu đen', 5000),
('crystal', 'Trân châu trắng', 5000),
('jelly', 'Thạch cà phê', 6000),
('pudding', 'Pudding', 8000),
('coconut', 'Dừa nạo', 4000),
('matcha-jelly', 'Thạch matcha', 5000),
('aloe', 'Nha đam', 6000);

-- Ice options
INSERT IGNORE INTO ice_options (id, name, value) VALUES
('no-ice', 'Không đá', 0),
('little-ice', 'Ít đá (25%)', 25),
('normal-ice', 'Đá vừa (50%)', 50),
('more-ice', 'Nhiều đá (75%)', 75),
('full-ice', 'Đá đầy (100%)', 100);

-- Sugar options
INSERT IGNORE INTO sugar_options (id, name, value) VALUES
('no-sugar', 'Không đường', 0),
('little-sugar', 'Ít đường (25%)', 25),
('normal-sugar', 'Đường vừa (50%)', 50),
('more-sugar', 'Nhiều đường (75%)', 75),
('full-sugar', 'Đường đầy (100%)', 100);

-- Size options
INSERT IGNORE INTO size_options (id, name, value, price_multiplier) VALUES
('size-s', 'Size S', 'S', 0.8),
('size-m', 'Size M', 'M', 1.0),
('size-l', 'Size L', 'L', 1.2);

-- Banner images
INSERT IGNORE INTO banner_images (id, src) VALUES
(1, '/images/481514790_1039929878172347_8606832626822187572_n.png'),
(2, '/images/474498460_956587323303302_7346476874932876470_n.jpg'),
(3, '/images/499236007_1099898072175527_6959317534763466490_n.png'),
(4, '/images/474505017_1006400948191907_1524309964112798066_n.jpg'),
(5, '/images/486574918_1055629866602348_7146931616085191084_n.jpg'),
(6, '/images/Chraming_Thai_Tea_Cover2.webp');
