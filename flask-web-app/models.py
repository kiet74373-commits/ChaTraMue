from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime, timezone, timedelta
from werkzeug.security import generate_password_hash, check_password_hash
import json

db = SQLAlchemy()

def get_vietnam_time():
    """Get current time in Vietnam timezone (UTC+7)"""
    vietnam_tz = timezone(timedelta(hours=7))
    return datetime.now(vietnam_tz).replace(tzinfo=None)

class User(UserMixin, db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    full_name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), nullable=True)
    address = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=get_vietnam_time)
    
    # Relationships
    orders = db.relationship('Order', backref='user', lazy=True)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def to_dict(self):
        return {
            'id': self.id,
            'email': self.email,
            'full_name': self.full_name,
            'phone': self.phone,
            'address': self.address,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

class Product(db.Model):
    __tablename__ = 'products'
    
    id = db.Column(db.Integer, primary_key=True)
    slug = db.Column(db.String(100), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Integer, nullable=False)  # Giá tính bằng VND
    image = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text, nullable=True)
    category = db.Column(db.String(50), nullable=False)
    featured = db.Column(db.Boolean, default=False)
    available_toppings = db.Column(db.Text, nullable=True)  # JSON string
    created_at = db.Column(db.DateTime, default=get_vietnam_time)
    
    def get_available_toppings(self):
        if self.available_toppings:
            return json.loads(self.available_toppings)
        return []
    
    def set_available_toppings(self, toppings_list):
        self.available_toppings = json.dumps(toppings_list)
    
    def to_dict(self):
        return {
            'id': str(self.id),
            'slug': self.slug,
            'name': self.name,
            'price': self.price,
            'image': self.image,
            'description': self.description,
            'category': self.category,
            'featured': self.featured,
            'availableToppings': self.get_available_toppings()
        }

class Topping(db.Model):
    __tablename__ = 'toppings'
    
    id = db.Column(db.String(50), primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Integer, nullable=False)  # Giá tính bằng VND
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'price': self.price
        }

class Order(db.Model):
    __tablename__ = 'orders'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    total = db.Column(db.Integer, nullable=False)  # Tổng tiền
    customer_info = db.Column(db.Text, nullable=False)  # JSON string với thông tin khách hàng
    order_date = db.Column(db.DateTime, default=get_vietnam_time)
    status = db.Column(db.String(20), default='pending')  # pending, confirmed, delivered, cancelled
    
    # Relationships
    items = db.relationship('OrderItem', backref='order', lazy=True, cascade='all, delete-orphan')
    
    def get_customer_info(self):
        if self.customer_info:
            return json.loads(self.customer_info)
        return {}
    
    def set_customer_info(self, customer_data):
        self.customer_info = json.dumps(customer_data)
    
    def to_dict(self):
        return {
            'id': str(self.id),
            'userId': str(self.user_id),
            'total': self.total,
            'customer': self.get_customer_info(),
            'orderDate': self.order_date.isoformat() if self.order_date else None,
            'status': self.status,
            'items': [item.to_dict() for item in self.items]
        }

class OrderItem(db.Model):
    __tablename__ = 'order_items'
    
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey('orders.id'), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('products.id'), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    price = db.Column(db.Integer, nullable=False)  # Giá tại thời điểm đặt hàng
    size = db.Column(db.String(10), default='M')  # S, M, L
    ice_level = db.Column(db.Integer, default=50)  # 0-100%
    sugar_level = db.Column(db.Integer, default=50)  # 0-100%
    selected_toppings = db.Column(db.Text, nullable=True)  # JSON string
    toppings_price = db.Column(db.Integer, default=0)
    total_price = db.Column(db.Integer, nullable=False)
    
    # Relationships
    product = db.relationship('Product', backref='order_items')
    
    def get_selected_toppings(self):
        if self.selected_toppings:
            return json.loads(self.selected_toppings)
        return []
    
    def set_selected_toppings(self, toppings_list):
        self.selected_toppings = json.dumps(toppings_list)
    
    def to_dict(self):
        return {
            'id': str(self.id),
            'productId': str(self.product_id),
            'product': self.product.to_dict() if self.product else None,
            'quantity': self.quantity,
            'price': self.price,
            'size': self.size,
            'iceLevel': self.ice_level,
            'sugarLevel': self.sugar_level,
            'selectedToppings': self.get_selected_toppings(),
            'toppingsPrice': self.toppings_price,
            'totalPrice': self.total_price
        }

# Options tables for ice, sugar, size
class IceOption(db.Model):
    __tablename__ = 'ice_options'
    
    id = db.Column(db.String(50), primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    value = db.Column(db.Integer, nullable=False)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'value': self.value
        }

class SugarOption(db.Model):
    __tablename__ = 'sugar_options'
    
    id = db.Column(db.String(50), primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    value = db.Column(db.Integer, nullable=False)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'value': self.value
        }

class SizeOption(db.Model):
    __tablename__ = 'size_options'
    
    id = db.Column(db.String(50), primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    value = db.Column(db.String(10), nullable=False)
    price_multiplier = db.Column(db.Float, nullable=False, default=1.0)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'value': self.value,
            'priceMultiplier': self.price_multiplier
        }

class BannerImage(db.Model):
    __tablename__ = 'banner_images'
    
    id = db.Column(db.Integer, primary_key=True)
    src = db.Column(db.String(255), nullable=False)
    alt = db.Column(db.String(255), nullable=True)
    
    def to_dict(self):
        return {
            'id': str(self.id),
            'src': self.src,
            'alt': self.alt
        }
